-- Run `nvim -u projects/which-key/init.lua` from the repository root to try
-- which-key with the local module and a handful of Normal-mode mappings.
-- Space is the leader. Set it before defining the mappings and configuring
-- which-key so `<leader>` expands the same way in both places. Use Space then
-- w to see the window actions. The mappings supply the actions and their
-- descriptions, and the groups below supply names for their shared prefixes.

vim.o.loadplugins = false
vim.opt.runtimepath:prepend(vim.fn.fnamemodify(debug.getinfo(1, 'S').source:sub(2), ':p:h'))
vim.g.mapleader = ' '
vim.o.timeoutlen = 400

local keymap = vim.keymap
keymap.set('n', '<leader>ws', '<Cmd>split<CR>', { desc = 'Split window horizontally' })
keymap.set('n', '<leader>wv', '<Cmd>vsplit<CR>', { desc = 'Split window vertically' })
keymap.set('n', '<leader>bd', '<Cmd>bdelete<CR>', { desc = 'Delete buffer' })
keymap.set('n', '<leader>t', '<Cmd>tabnew<CR>', { desc = 'Open new tab' })

require('which_key').setup {
	groups = {
		['<leader>w'] = 'Windows',
		['<leader>b'] = 'Buffers',
	},
}
