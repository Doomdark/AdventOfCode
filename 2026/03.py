from collections import Counter, deque, defaultdict

# Read the input
grid = open("03.in").read().splitlines()

R = len(grid)
C = len(grid[0])

count = 0

# Iterate over all the points

for r in range(R-1):
    for c in range(C-1):
        # Found a #
        if grid[r][c] == '#':
            _c = c+1
            while _c < C:
                # Found another one
                if grid[r][_c] == '#':
                    gap = _c - c
                    if r+gap < R and c+gap<C:
                        # Check the row N down
                        if grid[r+gap][c] == '#' and grid[r+gap][c+gap] == '#':
                            # OK, found one
                            count += 1
                # Next column
                _c += 1

print("Part 1:", count)

# Add on the rotated squares

for r in range(R):
    for c in range(C):
        # Found a #
        if grid[r][c] == '#':
            # Start on the next row and column
            _r = r+1
            _c = c+1
            while _r < R:
                while _c < C:
                    # Found another one
                    if grid[_r][_c] == '#':
                        rgap = _r - r
                        cgap = _c - c
                        if r+cgap < R and c-rgap>=0 and _r+cgap<R and _c-rgap>=0:
                            # Check the row N down
                            if grid[r+cgap][c-rgap] == '#' and grid[_r+cgap][_c-rgap] == '#':
                                # OK, found one
                                count += 1
                    # Next column
                    _c += 1
                # Next row
                _r += 1
                _c = c+1

print("Part 2:", count)
