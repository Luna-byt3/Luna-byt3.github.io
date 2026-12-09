vim.cmd("highlight clear")
vim.g.colors_name = "nocturne"
vim.api.nvim_set_hl(0, "Normal", {fg="#c7c9d2", bg="#101016"})
vim.api.nvim_set_hl(0, "Comment", {fg="#9195a6", italic=true})
vim.api.nvim_set_hl(0, "String", {fg="#a9c88d"})
vim.api.nvim_set_hl(0, "Keyword", {fg="#b7a5ed"})
