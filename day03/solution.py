# Advent of Code 2026 - Day 3
import sys


def count_straight_squares(lines):
    rows, cols = len(lines), len(lines[0])
    total = 0
    for r1 in range(rows):
        for r2 in range(r1 + 1, rows):
            size = r2 - r1
            for c in range(cols - size):
                if (lines[r1][c] == "#" and lines[r2][c] == "#"
                        and lines[r1][c + size] == "#" and lines[r2][c + size] == "#"):
                    total += 1
    return total


def count_any_squares(lines):
    trees = [(r, c) for r, row in enumerate(lines) for c, ch in enumerate(row) if ch == "#"]
    tree_set = set(trees)
    total = 0
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            r1, c1 = trees[i]
            r2, c2 = trees[j]
            dr, dc = r2 - r1, c2 - c1
            if (r1 - dc, c1 + dr) in tree_set and (r2 - dc, c2 + dr) in tree_set:
                total += 1
            if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
                total += 1
    return total // 4 


lines = sys.stdin.read().splitlines()
print(count_straight_squares(lines))
print(count_any_squares(lines))
