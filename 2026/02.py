from collections import Counter, deque, defaultdict

# Read the input
instructions = list(open("02.in").read().rstrip())

waypoints = deque(list('roygbv'))

def get_distance():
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

print("Part 1:", get_distance())

# Sort the program into name order
instructions = list(open("02.ex").read().rstrip())
count = Counter(instructions)
print(count)
d = ((count['r']) * 6) + 5 + ((count['v']-1) * 6) + 5 + ((count['b']-1) * 6) + 4 + ((count['y']-1) * 6) + 5 + ((count['o']-1) * 6)

print("Part 2:", d)
