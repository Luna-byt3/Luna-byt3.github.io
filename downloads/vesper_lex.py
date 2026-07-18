#!/usr/bin/env python3
import sys

def tokens(source):
    pos = 0
    while pos < len(source):
        if source[pos].isspace():
            pos += 1
            continue
        start = pos
        while pos < len(source) and source[pos] in "0123456789":
            pos += 1
        if start == pos:
            raise ValueError("expected digit at " + str(pos))
        yield ("INT", source[start:pos], start)

if __name__ == "__main__":
    for token in tokens(" ".join(sys.argv[1:])):
        print(token)
