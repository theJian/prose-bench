-- Show the available continuations of a Neovim key sequence. Define Neovim
-- mappings, then call `require('which_key').setup()` to enable hints in Normal
-- and Visual modes by default. An optional `desc` labels a mapping in the panel.
-- The fallback is its nonempty right-hand side or `Lua callback`. Pass `groups`
-- to label shared prefixes.
--
-- Setup and editor hooks call `refresh()` to read Neovim's mappings, rebuild
-- the current buffer's index for each configured mode, and install eligible
-- buffer-local triggers from that index. Call `refresh()` after adding or
-- removing mappings at runtime.
-- The index applies buffer-local overrides to global mappings. Buffer-local
-- triggers are limited to the first keys of longer mappings with no exact
-- mapping for those keys. Neovim keeps reserved keys such as count digits
-- and Normal-mode operator keys.
--
-- Neovim handles ordinary keys and complete mappings typed in time. A
-- first-key trigger normally calls `show` after Neovim's mapping wait
-- (`timeout` and `timeoutlen`).
-- `show` refreshes the current buffer's index before reading continuation keys
-- and uses that snapshot throughout the hint. With no key queued, it can list
-- choices in a floating window that leaves focus in place. An exact match or
-- a sequence missing from the index ends the hint. `show` removes the trigger
-- and replays the keys with their count and register. Neovim resolves the
-- replay against its current mappings.
-- After replay, SafeState rebuilds triggers for whichever buffer is current.
-- Macro playback skips continuation reads.
--
--   setup(opts)     Install hints and editor hooks.
--   refresh()       Pick up keymap changes in the current buffer.
--   show(prefix)    Start a hint from a prefix in Neovim key notation.
--   disable()       Cancel hints and remove the resources installed by setup.

local M = {}
local api, fn = vim.api, vim.fn
local defaults = {
	modes = { 'n', 'x' },
	groups = {},
	max_height = 12,
	min_column_width = 30,
	page_down = '<C-d>',
	page_up = '<C-u>',
}
local state = { caches = {}, generation = 0 }
local ns = api.nvim_create_namespace 'native-which-key'
local replay

local function encode_keys(notation)
	return vim.keycode(notation)
end

-- Neovim encodes special keys as three bytes. A three-byte modifier prefix
-- belongs to the following key, and an ordinary UTF-8 character stays whole.
local function split_keys(keys)
	local result, i = {}, 1
	while i <= #keys do
		local start = i
		if keys:byte(i) == 128 and keys:byte(i + 1) == 252 then
			i = i + 3
		end
		local byte = keys:byte(i)
		if not byte then
			break
		end
		i = i + (byte == 128 and 3 or byte < 192 and 1 or byte < 224 and 2 or byte < 240 and 3 or 4)
		result[#result + 1] = keys:sub(start, i - 1)
	end
	return result
end

local function current_mapping_mode()
	local current = api.nvim_get_mode().mode
	if current == 'n' or current == 'nt' or current == 'ntT' then
		return 'n'
	elseif current == 'v' or current == 'V' or current == '\22' then
		return 'x'
	end
end

local function hide_panel()
	if state.panel_win and api.nvim_win_is_valid(state.panel_win) then
		api.nvim_win_close(state.panel_win, true)
	end
	state.panel_win = nil
end

local function cancel_hint()
	local active = state.active
	if active and not active.cancelled then
		active.cancelled = true
		if active.reading then
			-- Wake getcharstr() so the cancelled hint can unwind.
			api.nvim_feedkeys(encode_keys '<Esc>', 'ni', false)
		end
	end
	hide_panel()
end

local function remove_triggers(buf, mapping_mode, only_key)
	local cache = state.caches[buf]
	if not cache or not api.nvim_buf_is_valid(buf) then
		return
	end
	for _, m in ipairs(mapping_mode and { mapping_mode } or state.opts.modes) do
		local index = cache[m]
		if index then
			for _, map in ipairs(api.nvim_buf_get_keymap(buf, m)) do
				local key = encode_keys(map.lhs)
				-- Compare callbacks to preserve mappings that replaced a trigger.
				if (not only_key or key == only_key) and index.owned[key] and map.callback == index.owned[key] then
					vim.keymap.del(m, map.lhs, { buffer = buf })
					index.owned[key] = nil
				end
			end
		end
	end
end

local function index_keymaps(buf, mapping_mode)
	local maps = {}
	for _, list in ipairs { api.nvim_get_keymap(mapping_mode), api.nvim_buf_get_keymap(buf, mapping_mode) } do
		for _, map in ipairs(list) do
			local key = encode_keys(map.lhs)
			-- Skip internal left-hand sides in the index. Native replay can
			-- still resolve them.
			if not key:find(encode_keys '<Plug>', 1, true) and not key:find(encode_keys '<SNR>', 1, true) then
				maps[key] = map
			end
		end
	end
	local root = { children = {}, count = 0 }
	-- Each edge is one key. The subtree count supplies the default group label.
	for key, map in pairs(maps) do
		local node = root
		for _, token in ipairs(split_keys(key)) do
			node.count = node.count + 1
			node.children[token] = node.children[token] or { children = {}, count = 0 }
			node = node.children[token]
		end
		node.count = node.count + 1
		node.map = map
	end
	return { root = root, owned = {} }
end

local function node_at(root, prefix)
	local node = root
	for _, token in ipairs(split_keys(prefix)) do
		node = node.children[token]
		if not node then
			return
		end
	end
	return node
end

local function label(map)
	return map.desc or (map.rhs and map.rhs ~= '' and map.rhs) or 'Lua callback'
end

local function entries(node, prefix)
	local result = {}
	for key, child in pairs(node.children) do
		local group = state.groups[prefix .. key]
		result[#result + 1] = {
			key = fn.keytrans(key),
			text = child.map and label(child.map) or ('+ ' .. (group or (child.count .. ' mappings'))),
		}
	end
	table.sort(result, function(a, b)
		return a.key < b.key
	end)
	return result
end

local function fit(text, width)
	text = text:gsub('[\r\n\t]', ' ')
	if fn.strdisplaywidth(text) <= width then
		return text
	end
	local lo, hi = 0, fn.strchars(text)
	while lo < hi do
		local mid = math.ceil((lo + hi) / 2)
		if fn.strdisplaywidth(fn.strcharpart(text, 0, mid)) <= width - 1 then
			lo = mid
		else
			hi = mid - 1
		end
	end
	return fn.strcharpart(text, 0, lo) .. '…'
end

local function render_panel(active, node)
	local items = entries(node, active.keys)
	if #items == 0 or vim.o.lines < 5 or vim.o.columns < 10 then
		hide_panel()
		return
	end
	local width = math.max(1, vim.o.columns - 2)
	local cols = math.max(1, math.floor(width / state.opts.min_column_width))
	cols = math.min(cols, #items)
	local cell = math.floor(width / cols)
	local rows = math.min(math.ceil(#items / cols), state.opts.max_height - 1, vim.o.lines - 4)
	local size = rows * cols
	local pages = math.ceil(#items / size)
	active.page = math.min(active.page or 1, pages)
	active.pages = pages
	active.down = not node.children[encode_keys(state.opts.page_down)] and encode_keys(state.opts.page_down) or nil
	active.up = not node.children[encode_keys(state.opts.page_up)] and encode_keys(state.opts.page_up) or nil
	local title = fn.keytrans(active.keys)
	if state.groups[active.keys] then
		title = title .. ' — ' .. state.groups[active.keys]
	end
	if pages > 1 then
		title = title .. ('  [%d/%d]'):format(active.page, pages)
		if active.down then
			title = title .. '  ' .. state.opts.page_down .. ' next'
		end
		if active.up then
			title = title .. '  ' .. state.opts.page_up .. ' previous'
		end
	end
	local lines, highlights = { fit(title, width) }, {}
	for row = 1, rows do
		local line = ''
		for col = 1, cols do
			local item = items[(active.page - 1) * size + (col - 1) * rows + row]
			if item then
				local text = fit(item.key .. '  ' .. item.text, cell - 2)
				highlights[#highlights + 1] = { row, #line, #line + math.min(#item.key, #text) }
				line = line .. text .. string.rep(' ', cell - fn.strdisplaywidth(text))
			end
		end
		lines[#lines + 1] = line
	end
	if not state.panel_buf or not api.nvim_buf_is_valid(state.panel_buf) then
		state.panel_buf = api.nvim_create_buf(false, true)
		vim.bo[state.panel_buf].bufhidden = 'hide'
		vim.bo[state.panel_buf].filetype = 'which-key'
	end
	api.nvim_buf_set_lines(state.panel_buf, 0, -1, false, lines)
	api.nvim_buf_clear_namespace(state.panel_buf, ns, 0, -1)
	api.nvim_buf_set_extmark(state.panel_buf, ns, 0, 0, { end_row = 1, hl_group = 'Title' })
	for _, hl in ipairs(highlights) do
		api.nvim_buf_set_extmark(state.panel_buf, ns, hl[1], hl[2], { end_col = hl[3], hl_group = 'Special' })
	end
	local config = {
		relative = 'editor',
		row = math.max(0, vim.o.lines - #lines - math.max(1, vim.o.cmdheight) - 1),
		col = 1,
		width = width,
		height = #lines,
		style = 'minimal',
		focusable = false,
		border = 'none',
		zindex = 60,
		noautocmd = true,
	}
	if state.panel_win and api.nvim_win_is_valid(state.panel_win) then
		api.nvim_win_set_config(state.panel_win, config)
	else
		state.panel_win = api.nvim_open_win(state.panel_buf, false, config)
		vim.wo[state.panel_win].winhighlight = 'Normal:NormalFloat'
		vim.wo[state.panel_win].wrap = false
	end
	vim.cmd.redraw()
end

local function install_triggers(buf, mapping_mode, index)
	for key, child in pairs(index.root.children) do
		-- Leave count, register, cancel, and Normal command entry keys to Neovim.
		local reserved = key:match '^[0-9"\27]$'
			or key == encode_keys '<C-c>'
			or (mapping_mode == 'n' and key:match '^[dcyrq@]$')
		if not child.map and next(child.children) and not reserved then
			local callback = function()
				if api.nvim_get_mode().mode:match '^ni' then
					-- Preserve one-shot Normal mode entered with Insert-mode CTRL-O.
					replay {
						buf = buf,
						mode = mapping_mode,
						keys = key,
						count = vim.v.count,
						register = vim.v.register,
						temporary = true,
					}
					return
				end
				M.show(fn.keytrans(key))
			end
			vim.keymap.set(mapping_mode, fn.keytrans(key), callback, {
				buffer = buf,
				silent = true,
				desc = 'Which-key prefix',
			})
			index.owned[key] = callback
		end
	end
end

--- Rebuild the current buffer's index and triggers while enabled. Call after
--- editing keymaps at runtime to discover those changes. During an active hint
--- or replay, return immediately and defer the rebuild. A deferred rebuild
--- uses whichever buffer is current when it runs.
function M.refresh()
	if not state.enabled then
		return
	end
	if state.replaying or state.active then
		state.pending = true
		return
	end
	local buf = api.nvim_get_current_buf()
	if buf == state.panel_buf then
		return
	end
	remove_triggers(buf)
	local cache = {}
	state.caches[buf] = cache
	for _, m in ipairs(state.opts.modes) do
		cache[m] = index_keymaps(buf, m)
		install_triggers(buf, m, cache[m])
	end
	state.pending = false
end

local function request_refresh()
	if state.queued then
		return
	end
	state.queued = true
	local generation = state.generation
	vim.schedule(function()
		if state.generation == generation then
			state.queued = false
			M.refresh()
		end
	end)
end

replay = function(active)
	-- Remove the first-key trigger so feeding the sequence can reach native
	-- mappings. Remap the replayed keys ahead of any remaining typeahead.
	remove_triggers(active.buf, active.mode, split_keys(active.keys)[1])
	state.replaying = true
	local context = (active.register ~= '"' and '"' .. active.register or '')
	if active.register == '=' then
		context = context .. encode_keys '<CR>'
	end
	context = context .. (active.count > 0 and tostring(active.count) or '')
	api.nvim_feedkeys((active.temporary and encode_keys '<C-o>' or '') .. context .. active.keys, 'mi', false)
end

--- Show a hint for a nonempty prefix in Neovim key notation, such as `<leader>w`.
--- The call is a no-op while disabled, outside a configured mode, or while
--- another hint is active.
--- The hint uses the current buffer's index refreshed on entry. See
--- `refresh()` for when later rebuilds can run.
--- This can wait for input, then feed the supplied prefix and any collected
--- continuation keys to Neovim, which can execute mappings or native commands.
--- An exact or unmatched prefix goes straight to replay without opening the panel.
--- Escape, Ctrl-C, disabling, or leaving the original buffer, window, tab, or
--- mapping mode cancels the hint and discards the collected sequence.
--- When the original buffer is still current, the user's Escape or Ctrl-C
--- can be forwarded on its own to Neovim.
function M.show(prefix)
	local mapping_mode = current_mapping_mode()
	if not state.enabled or state.active or not vim.tbl_contains(state.opts.modes, mapping_mode) then
		return
	end
	local active = {
		buf = api.nvim_get_current_buf(),
		win = api.nvim_get_current_win(),
		mode = mapping_mode,
		keys = encode_keys(prefix),
		count = vim.v.count,
		register = vim.v.register,
		page = 1,
	}
	state.replaying = false
	M.refresh()
	state.active = active
	local ok, err = xpcall(function()
		local root = state.caches[active.buf][mapping_mode].root
		while not active.cancelled do
			local node = node_at(root, active.keys)
			if not node or node.map or not next(node.children) or fn.reg_executing() ~= '' then
				break
			end
			local key = fn.getcharstr(0)
			if key == '' then
				render_panel(active, node)
				active.reading = true
				key = fn.getcharstr()
				active.reading = false
			end
			if active.cancelled or key == encode_keys '<Esc>' or key == encode_keys '<C-c>' then
				active.cancel_key = not active.cancelled and key or nil
				active.cancelled = true
				break
			end
			if active.pages and active.pages > 1 and (key == active.down or key == active.up) then
				active.page = (active.page - 1 + (key == active.down and 1 or -1)) % active.pages + 1
			else
				active.keys = active.keys .. key
				active.page, active.pages = 1, nil
			end
		end
	end, debug.traceback)
	hide_panel()
	state.active = nil
	if not ok then
		active.cancelled = true
		if tostring(err):find('Keyboard interrupt', 1, true) or tostring(err):find('Vim:Interrupt', 1, true) then
			active.cancel_key = encode_keys '<Esc>'
		else
			vim.notify('Which-key: ' .. tostring(err), vim.log.levels.ERROR)
		end
	end
	if not active.cancelled and state.enabled and api.nvim_get_current_buf() == active.buf then
		replay(active)
	else
		if active.cancel_key and api.nvim_get_current_buf() == active.buf then
			api.nvim_feedkeys(active.cancel_key, 'ni', false)
		end
		if state.pending then
			request_refresh()
		end
	end
end

--- Close the panel and wake any hint waiting for input. Remove the module's
--- triggers, editor hooks, and panel buffer, preserving mappings that have
--- replaced a trigger. Invalidate refreshes queued by the previous setup.
function M.disable()
	cancel_hint()
	for buf in pairs(state.caches) do
		remove_triggers(buf)
	end
	if state.augroup then
		api.nvim_del_augroup_by_id(state.augroup)
	end
	if state.panel_buf and api.nvim_buf_is_valid(state.panel_buf) then
		api.nvim_buf_delete(state.panel_buf, { force = true })
	end
	state = { caches = {}, generation = state.generation + 1 }
end

--- Install hints and editor hooks, replacing the previous setup before
--- validating opts. A validation error leaves hints disabled. Omit opts to
--- use the defaults above.
--- `modes` is a list of 'n' (Normal) and 'x' (Visual). `groups` maps prefixes in
--- Neovim key notation to labels for hint entries without an exact mapping
--- and for panel titles.
--- `max_height` caps panel rows including the title (minimum 2).
--- `min_column_width` sets the target width in display columns (minimum 8).
--- `page_down` and `page_up` accept single keys in Neovim key notation. A
--- continuation in the keymap index takes precedence over either paging key.
function M.setup(opts)
	M.disable()
	state.opts = vim.tbl_deep_extend('force', defaults, opts or {})
	assert(state.opts.max_height >= 2 and state.opts.min_column_width >= 8, 'Invalid which-key panel dimensions')
	for _, m in ipairs(state.opts.modes) do
		assert(m == 'n' or m == 'x', 'Which-key supports n and x modes')
	end
	state.groups = {}
	for key, name in pairs(state.opts.groups) do
		state.groups[encode_keys(key)] = name
	end
	state.enabled = true
	state.augroup = api.nvim_create_augroup('NativeWhichKey', { clear = true })
	api.nvim_create_autocmd(
		{ 'VimEnter', 'BufEnter', 'FileType', 'LspAttach', 'LspDetach', 'SourcePost', 'PackChanged' },
		{
			group = state.augroup,
			callback = request_refresh,
		}
	)
	api.nvim_create_autocmd('SafeState', {
		group = state.augroup,
		callback = function()
			if state.replaying then
				state.replaying = false
				M.refresh()
			end
		end,
	})
	api.nvim_create_autocmd({ 'BufLeave', 'WinLeave', 'TabLeave' }, { group = state.augroup, callback = cancel_hint })
	api.nvim_create_autocmd('ModeChanged', {
		group = state.augroup,
		callback = function()
			if state.active and current_mapping_mode() ~= state.active.mode then
				cancel_hint()
			end
		end,
	})
	api.nvim_create_autocmd('VimResized', {
		group = state.augroup,
		callback = function()
			local active = state.active
			if active and not active.cancelled then
				local node = node_at(state.caches[active.buf][active.mode].root, active.keys)
				if node then
					render_panel(active, node)
				end
			end
		end,
	})
	api.nvim_create_autocmd('BufWipeout', {
		group = state.augroup,
		callback = function(ev)
			state.caches[ev.buf] = nil
		end,
	})
	M.refresh()
end

return M
