#!/bin/sh
# Early exercise example; known to split names containing spaces.
for f in $(ls); do
    echo "$f"
done
