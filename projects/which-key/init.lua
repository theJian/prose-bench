--- Launch the which-key demo with `nvim -u projects/which-key/init.lua`
--- from the repository root. This config disables plugin loading and adds
--- the local fixture to Neovim's runtime path. It sets Space as the leader
--- and sets a 400 ms mapping timeout.
---
--- The config registers window, buffer and tab commands, then calls
--- `which_key.setup` with the labels for the Windows and Buffers groups.
--- Press Space and pause for hints. Press `w` then `s` to split the window.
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
