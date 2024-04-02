#!/bin/sh
dir=${1:-.}
for f in "$dir"/*; do
    printf '%s\n' "$f"
done
