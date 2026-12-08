#!/bin/sh

usage() { printf '%s\n' 'usage: sh littlefetch.sh [--host]'; }
if [ "$#" -gt 1 ]; then
    usage >&2
    exit 2
fi
case "${1-}" in
    --help) usage; exit 0 ;;
    --host|'') ;;
    *) usage >&2; exit 2 ;;
esac

printf 'user: %s\n' "${USER:-unknown}"
printf 'os: %s\n' "$(uname -s 2>/dev/null || printf unknown)"
printf 'shell: %s\n' "${SHELL:-unknown}"
if [ "${1-}" = --host ]; then
    printf 'host: %s\n' "$(uname -n 2>/dev/null || printf unknown)"
fi
