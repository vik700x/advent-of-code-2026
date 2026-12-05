# Advent of Code 2026 - Day 5
MAX_DIGITS = 4


def press(button, x, capped=False):
    """Apply one button to the number x.

    If capped is True (Part 2), a press that would make the number
    longer than MAX_DIGITS digits leaves x unchanged.
    """
    def fits(n):
        return not capped or len(str(n)) <= MAX_DIGITS

    if button == "oct":
        result = int(oct(x)[2:])
        return result if fits(result) else x
    if button == "bksp":
        return x // 10
    if "->" in button:
        a, b = button.split("->")
        return int(str(x).replace(a, b))
    if button[0] == "*":
        result = x * int(button[1:])
        return result if fits(result) else x
    if button[0] == "/":
        return x // int(button[1:])

    # Otherwise it is a digit button: append it to the end
    appended = str(x) + button
    if capped and len(appended) > MAX_DIGITS:
        return x
    return int(appended)


def reachable_in_presses(buttons, presses):
    """Part 1: every number reachable from 0 in at most this many presses."""
    nums = {0}
    for _ in range(presses):
        nums |= {press(b, x) for x in nums for b in buttons}
    return nums


def reachable_capped(buttons):
    """Part 2: BFS over every number reachable from 0 within the digit cap."""
    nums = {0}
    frontier = {0}
    while frontier:
        new = {press(b, x, capped=True) for x in frontier for b in buttons} - nums
        nums |= new
        frontier = new
    return nums


buttons = [token[1:-1] for token in input().split()]
print(sum(reachable_in_presses(buttons, 3)))
print(sum(reachable_capped(buttons)))
