# not imported yet
{ pkgs, ... }:
{
  programs.git.enable = true;
  programs.zsh.enable = true;
  home.packages = with pkgs; [ yazi zathura ];
  # TODO: move init.lua without rewriting it in nix
  # home.stateVersion: keep the original value once initialized
}
