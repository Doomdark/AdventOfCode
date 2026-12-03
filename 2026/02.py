from collections import Counter, deque

# Read the input
instructions = list(open("02.in").read().rstrip())

waypoints = deque(list('roygbv'))

def get_distance(instructions):
    global waypoints
    total = 0
    for i in instructions:
        # Always move at least once
        waypoints.rotate(-1)
        move = 1
        # Move until we get to the next waypoint
        while i != waypoints[0]:
            waypoints.rotate(-1)
            move += 1
        # How far did we move this time?
        total += move
    return total

print("Part 1:", get_distance(instructions))

# Reset the waypoints
waypoints = deque(list('roygbv'))
# Count how many of each waypoint we need to get to
count = Counter(instructions)
# Sort by letters which are furthest apart and do the same distance function on them. There aren't any greens in my input.
i = ['r'] * count['r'] + ['v'] * count['v'] + ['b'] * count['b'] + ['y'] * count['y'] + ['o'] * count['o']
# Now run the same distance function again
print("Part 2:", get_distance(i))
