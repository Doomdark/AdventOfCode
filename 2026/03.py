from collections import Counter, deque, defaultdict

# Read the input
grid = open("03.in").read().splitlines()

R = len(grid)
C = len(grid[0])

count = 0

# Iterate over all the points

for r in range(R-1):
    for c in range(C-1):
        # Found a #. This is the top left corner.
        if grid[r][c] == '#':
            # We're looking for the top right corner of the square now, on the same row.
            _c = c+1
            while _c < C:
                # Found another one
                if grid[r][_c] == '#':
                    gap = _c - c
                    if r+gap<R and c+gap<C:
                        # Check the row N down
                        if grid[r+gap][c] == '#' and grid[r+gap][c+gap] == '#':
                            # OK, found one
                            count += 1
                # Next column
                _c += 1

print("Part 1:", count)

# Add on the rotated squares

for r in range(R-1):
    for c in range(C-1):
        # Found a #. This is top-left again, just like above.
        if grid[r][c] == '#':
            # Start on the next row and column because a rotated next corner can't be on the same row.
            _r = r+1
            _c = c+1
            # Keep going on the row and columns looking for #
            while _r < R:
                while _c < C:
                    # Found another one
                    if grid[_r][_c] == '#':
                        # What are the distances between the corners? All the others must match.
                        rgap = _r - r
                        cgap = _c - c
                        # Are either of the other two corners off grid?
                        if r+cgap < R and c-rgap>=0 and _r+cgap<R and _c-rgap>=0:
                            # Are the other two corners both #?
                            if grid[r+cgap][c-rgap] == '#' and grid[_r+cgap][_c-rgap] == '#':
                                # OK, found one
                                count += 1
                    # Next column
                    _c += 1
                # Next row
                _r += 1
                # Reset the column back to where we started
                _c = c+1

print("Part 2:", count)
