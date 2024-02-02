#!/bin/sh
dir=.
for f in "$dir"/*; do
    printf '%s\n' "$f"
done
