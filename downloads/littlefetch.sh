#!/bin/sh
printf 'user: %s\n' "${USER:-unknown}"
printf 'os: %s\n' "$(uname -s)"
printf 'shell: %s\n' "${SHELL:-unknown}"
