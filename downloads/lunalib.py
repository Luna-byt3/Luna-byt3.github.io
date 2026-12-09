"""Small text helpers."""
def trim(s):
    return s.strip()

def normalize(s):
    return " ".join(s.split())

def first_line(s):
    return s.split("\n", 1)[0]

def nonempty(lines):
    return [line for line in lines if line.strip()]
