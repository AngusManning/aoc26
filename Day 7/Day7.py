import re
instructions = open("Input.txt").readlines()

assignments = {}

midpoints = {}

location_re = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
relative_re = re.compile(r"([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)")
midpoint_re = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

count = 1
total = len(instructions)
prior_loop_remaining = total

while "SHOVEL" not in assignments or "X" not in assignments:
    for instruction in instructions:
        location_match = location_re.match(instruction)
        if location_match:
            assignments[location_match.group(1)] = (int(location_match.group(2)), int(location_match.group(3)))
            instructions.remove(instruction)
            continue

        relative_match = relative_re.match(instruction)
        if relative_match:
            if relative_match.group(1) in assignments:
                coord = assignments[relative_match.group(1)]
                assignments[relative_match.group(4)] = (coord[0] - int(relative_match.group(2)), coord[1] - int(relative_match.group(3)))
                instructions.remove(instruction)
                continue
            if relative_match.group(4) in assignments:
                coord = assignments[relative_match.group(4)]
                assignments[relative_match.group(1)] = (coord[0] + int(relative_match.group(2)), coord[1] + int(relative_match.group(3)))
                instructions.remove(instruction)
                continue

        midpoint_match = midpoint_re.match(instruction)
        if midpoint_match:
            if midpoint_match.group(1) in assignments and midpoint_match.group(2) in assignments:
                midpoint = assignments[midpoint_match.group(1)]
                end = assignments[midpoint_match.group(2)]
                assignments[midpoint_match.group(3)] = (end[0] + 2 * (midpoint[0] - end[0]), end[1] + 2 * (midpoint[1] - end[1]))
                instructions.remove(instruction)
                continue
            elif midpoint_match.group(1) in assignments and midpoint_match.group(3) in assignments:
                midpoint = assignments[midpoint_match.group(1)]
                end = assignments[midpoint_match.group(3)]
                assignments[midpoint_match.group(2)] = (end[0] + 2 * (midpoint[0] - end[0]), end[1] + 2 * (midpoint[1] - end[1]))
                instructions.remove(instruction)
                continue
            elif midpoint_match.group(2) in assignments and midpoint_match.group(3) in assignments:
                coord1 = assignments[midpoint_match.group(2)]
                coord2 = assignments[midpoint_match.group(3)]
                assignments[midpoint_match.group(1)] = ((coord1[0] + coord2[0]) / 2, (coord1[1] + coord2[1]) / 2)
                instructions.remove(instruction)
                continue

    print(f"Loop {count} - remaining: {len(instructions)}/{total} - ({len(instructions)/ total:.2%})")
    count += 1

    if len(instructions) == prior_loop_remaining:
        print("WEE WOO WEE WOO!\nSolver has got stuck")
        print("".join(instructions))
        break
    else:
        prior_loop_remaining = len(instructions)

print(f"{assignments["SHOVEL"]=}")
print(f"{assignments["X"]=}")


# Do via constraints?
#
# Start at instruction to evaluate
# Evaluate
#
# If any 2 known in a between statement