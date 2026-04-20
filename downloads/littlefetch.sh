#!/bin/sh
printf 'user: %s\n' "$USER"
printf 'os: %s\n' "$(uname -s)"
printf 'shell: %s\n' "$SHELL"
