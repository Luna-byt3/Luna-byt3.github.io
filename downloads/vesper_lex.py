#!/usr/bin/env python3
"""Vesper lexer experiment. Tokens carry zero-based character offsets."""
import sys

DIGITS = "0123456789"
LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_"
KEYWORDS = {"fn": "FN", "let": "LET", "return": "RETURN", "i32": "I32"}
PUNCT = {"(": "LPAREN", ")": "RPAREN", "{": "LBRACE", "}": "RBRACE",
         ":": "COLON", "=": "EQUAL", ";": "SEMICOLON"}


def tokens(source):
    pos = 0
    while pos < len(source):
        start = pos
        ch = source[pos]
        pos += 1
        if ch.isspace():
            continue
        if ch in DIGITS:
            while pos < len(source) and source[pos] in DIGITS:
                pos += 1
            kind = "INT"
        elif ch in LETTERS:
            while pos < len(source) and source[pos] in LETTERS + DIGITS:
                pos += 1
            kind = KEYWORDS.get(source[start:pos], "IDENT")
        elif ch == "-" and pos < len(source) and source[pos] == ">":
            pos += 1
            kind = "ARROW"
        elif ch in PUNCT:
            kind = PUNCT[ch]
        else:
            raise ValueError(f"unrecognized character {ch!r} at {start}")
        yield (kind, source[start:pos], start)


if __name__ == "__main__":
    try:
        for token in tokens(" ".join(sys.argv[1:])):
            print(token)
    except ValueError as err:
        print(err, file=sys.stderr)
        sys.exit(1)
