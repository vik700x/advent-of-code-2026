# Advent of Code 2026 - Day 4
import sys


def smallest_period(s):
    """Smallest p where every p-th character matches ('?' matches anything)."""
    for p in range(1, len(s) + 1):
        ok = True
        for r in range(p):
            group = set(s[r::p])
            group.discard("?")
            if len(group) > 1:
                ok = False
                break
        if ok:
            return p
    return len(s)


lines = sys.stdin.read().splitlines()

# Part 1: add up the smallest period of each line
print(sum(smallest_period(s) for s in lines))

# Part 2: smallest period of all the lines joined together
print(smallest_period("".join(lines)))
