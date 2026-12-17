from collections import deque

buttons = open('05.in').read().split()

# All the outcomes
def evaluate(a,button,part2):
    result = 0
    if button.startswith('[/'):
        divider = int(button.replace('[','').replace(']','').replace('/',''))
        result = a//divider
    elif '->' in button:
        i,j = button[1:-1].split('->')
        _a = str(a)
        __a = _a.replace(i, j)
        result = int(__a)
    elif button.startswith('[*'):
        multiplier = int(button.replace('[','').replace(']','').replace('*',''))
        result = a*multiplier
    elif button == '[oct]':
        result = int(oct(a)[2:])
    elif button == '[bksp]':
        if a == 0:
            result = 0
        else:
            _a = str(a)
            if len(_a) == 1:
                result = 0
            else:
                result = int(_a[:-1])
    else:
        _a = str(a)
        __a = _a + button[1:-1]
        result = int(__a)

    # For part 2 we return only a max of 4 characters
    if not part2:
        return result
    else:
        if len(str(result)) > 4:
            return a
        else:
            return result

def bfs(part2=False):
    # Start point
    q = deque()
    q.append((0, 0))
    unique = set()
    while q:
        # Get the current values off the stack
        val, depth = q.popleft()
        # Add the value to the unique set
        unique.add(val)
        # Part 1 stops at a depth of 3 presses
        if not part2 and depth == 3:
            continue
        # Try all the buttons
        for button in buttons:
            # What's the new value?
            nval = evaluate(val, button, part2)
            # If the new value isn't already in the set then don't add it
            if nval not in unique:
                q.append((nval, depth+1))
    # Return the unique set of number
    return unique

print('Part 1:', sum(bfs()))
print('Part 2:', sum(bfs(True)))
