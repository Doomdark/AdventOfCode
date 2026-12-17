# Read the input
lines = open("04.in").read().splitlines()

def solve(line):

    # Make an exception so we can break out of the loop
    class Break(Exception):
        pass

    # For each possible string length multiple
    for candidate_length in range(1, len(line)+1):
        # Get the starting string
        candidate_string = list(line[:candidate_length])
        pos = 0
        try:
            # Move along the line length
            while pos < len(line):
                # Test each character in the candidate_length
                for x, char in enumerate(candidate_string):
                    # Run out of characters in the line so stop
                    if pos + x >= len(line):
                        break
                    # There's a ? or a matching character in the repeat
                    if line[pos+x] == '?' or char == line[pos+x]:
                        continue
                    # Replace a question mark with the repeat character
                    elif char == '?':
                        candidate_string[x] = line[pos+x]
                    else: # Otherwise nothing matches so break out of this attempt
                        raise(Break)
                # Move up by a candidate_length amount to try to do the next match
                pos += candidate_length
        # If we raised break then try to find the next match
        except Break:
            continue

        # Found a matching length which repeats OK
        return candidate_length

    # No matches found so it must be the length of the whole line
    return len(line)

print("Part 1:", sum([solve(l) for l in lines]))
print("Part 2:", solve(''.join([l for l in lines])))
