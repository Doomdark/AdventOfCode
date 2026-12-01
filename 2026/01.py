from collections import Counter

# Read the input
lines = [int(x) for x in open("01.in").read().splitlines()]

# Find the most common
most = Counter(lines).most_common()

print("Part 1:", most[0][0] * most[1][0] * most[2][0])
print("Part 2:", most[-1][0] * most[-2][0] * most[-3][0])
