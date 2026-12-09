# excerpt from the laptop config; hardware and stateVersion omitted
{ config, pkgs, ... }:
{
  nix.settings.experimental-features = [ "nix-command" "flakes" ];
  networking.hostName = "thinkpad";
  programs.hyprland.enable = true;
  programs.zsh.enable = true;
  environment.systemPackages = with pkgs; [
    neovim git kitty tmux fastfetch ripgrep
  ];
  # TODO: move the user packages out of here
  # TODO: printing
}
