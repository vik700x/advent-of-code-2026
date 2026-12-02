# Advent of Code 2026 - Day 2


def count_steps(program):
    wayfinds = ["r", "o", "y", "g", "b", "v"]
    count = 0
    for i in program:
        if i == wayfinds[0]:
            count += 6
        else:
            index = wayfinds.index(i)
            count += index
            wayfinds = wayfinds[index:] + wayfinds[:index]
    return count


program = list(input())

# Part 1
print(count_steps(program))

# Part 2: reorder the program by colour, then count again
order = ["r", "v", "b", "g", "y", "o"]
new_program = []
for i in order:
    for j in program:
        if i == j:
            new_program.append(j)
print(count_steps(new_program))
