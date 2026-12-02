from collections import Counter, deque, defaultdict
from itertools import combinations

# Read the input
instructions = list(open("02.in").read().rstrip())

waypoints = deque(list('roygbv'))

def get_distance(instructions):
    total = 0
    for i in instructions:
       # Always move at least once
       waypoints.rotate(-1)
       move = 1
       while i != waypoints[0]:
           waypoints.rotate(-1)
           move += 1

       total += move
    return total

print("Part 1:", get_distance(instructions))

# Reset everything
waypoints = deque(list('roygbv'))
instructions = list(open("02.in").read().rstrip())
count = Counter(instructions)
# Sort by letters which are furthest apart and do the same distance function on them. There aren't any greens in my input.
_i = ['r'] * count['r'] + ['v'] * count['v'] + ['b'] * count['b'] + ['y'] * count['y'] + ['o'] * count['o']
print("Part 2:", get_distance(_i))
