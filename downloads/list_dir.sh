#!/bin/sh
# Small non-recursive directory listing exercise.
if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
    printf 'usage: list_dir.sh DIRECTORY\n' >&2
    exit 2
fi
for f in "$1"/*; do
    [ -e "$f" ] || [ -L "$f" ] || continue
    printf '%s\n' "$f"
done
