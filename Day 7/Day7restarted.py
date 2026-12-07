import re
import numpy as np

def add_relative_loc(label_to, label_from, vector):
    if label_from not in relative_locations:
        relative_locations[label_from] = {}
    if label_to not in relative_locations:
        relative_locations[label_to] = {}

    relative_locations[label_to][label_from] = vector
    relative_locations[label_from][label_to] = -vector

def add_midpoint(midpoint, end1, end2):
    midpoints.append((midpoint, end1, end2))

instructions = open("Input.txt")
# instructions = open("Test.txt")
# instructions = open("Test2.txt")

# Keep track of known locations -> format of label : coord
known_locations = {}

# Keep track of relative locations -> format of label_to : {label_from : vector_from}
relative_locations = {}

# Keep track of midpoints -> format of midpoint: [(one end, other end)]
midpoints = []

labels = set()

# Parse in all instructions from the file
location_re = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
relative_re = re.compile(r"([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)")
midpoint_re = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
for instruction in instructions:
    #Specified location
    location_match = location_re.match(instruction)
    if location_match:
        labels.add(location_match.group(1))
        known_locations[location_match.group(1)] = np.array([int(location_match.group(2)), int(location_match.group(3))], dtype=int)
        continue

    #Relative location
    relative_match = relative_re.match(instruction)
    if relative_match:
        labels.add(relative_match.group(1))
        labels.add(relative_match.group(4))
        relation_vector = np.array([int(relative_match.group(2)), int(relative_match.group(3))], dtype=int)
        add_relative_loc(relative_match.group(1), relative_match.group(4), relation_vector)

    #Midpoints
    midpoint_match = midpoint_re.match(instruction)
    if midpoint_match:
        labels.add(midpoint_match.group(1))
        labels.add(midpoint_match.group(2))
        labels.add(midpoint_match.group(3))
        add_midpoint(midpoint_match.group(1), midpoint_match.group(2), midpoint_match.group(3))

print("Parsed all given instructions")

# Inferences we can make:
#   Resolving locations:
#       1. Relative location when the other location is resolved
#       2. Midpoint when the two other locations are known
#   Relative locations:
#       3. Relative location when the other location has a relative location
#       4. Midpoint when the two other locations have locations relative to each other
#       5. Equality when two labels appear with the same other two labels in a midpoint constraint
# TODO:       6. When 2 corresponding points in 2 midpoint constraints have parallel/identical relative vectors, the 3rd does too

# Inference (5)
for midpoint in midpoints:
    for midpoint2 in midpoints:
        if midpoint == midpoint2:
            continue
        # A-B-C A-B-D
        if midpoint[0] == midpoint2[0] and midpoint[1] == midpoint2[1]:
            add_relative_loc(midpoint[2], midpoint2[2], np.zeros(2))
            print(f"(5.1) Inferred {midpoint[2]} and {midpoint2[2]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")
            something_happened = True
        # A-B-C D-B-A
        if midpoint[0] == midpoint2[0] and midpoint[1] == midpoint2[2]:
            add_relative_loc(midpoint[2], midpoint2[1], np.zeros(2))
            print(f"(5.2) Inferred {midpoint[2]} and {midpoint2[1]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")
            something_happened = True
        # A-B-C C-B-D
        if midpoint[0] == midpoint2[0] and midpoint[2] == midpoint2[1]:
            add_relative_loc(midpoint[1], midpoint2[2], np.zeros(2))
            print(f"(5.3) Inferred {midpoint[1]} and {midpoint2[2]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")
        # A-B-C D-B-C
        if midpoint[0] == midpoint2[0] and midpoint[2] == midpoint2[2]:
            add_relative_loc(midpoint[1], midpoint2[1], np.zeros(2))
            print(f"(5.4) Inferred {midpoint[1]} and {midpoint2[1]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")
        # A-B-C A-D-C
        if midpoint[1] == midpoint2[1] and midpoint[2] == midpoint2[2]:
            add_relative_loc(midpoint[0], midpoint2[0], np.zeros(2))
            print(f"(5.5) Inferred {midpoint[0]} and {midpoint2[0]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")
        # A-B-C C-D-A
        elif midpoint[1] == midpoint2[2] and midpoint[2] == midpoint2[1]:
            add_relative_loc(midpoint[0], midpoint2[0], np.zeros(2))
            print(f"(5.6) Inferred {midpoint[0]} and {midpoint2[0]} are identical as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint2[0]} is the midpoint of {midpoint2[1]} and {midpoint2[2]}")


while "SHOVEL" not in known_locations or "X" not in known_locations:
    something_happened = False
    entries_to_delete = set()
    relative_locations_to_add = []
    for label_to in relative_locations.keys():
        if label_to in known_locations:
            entries_to_delete.add(label_to)
            continue
        for label_from in relative_locations[label_to].keys():
            # Inference (1)
            if label_from in known_locations:
                known_locations[label_to] = known_locations[label_from] + relative_locations[label_to][label_from]
                entries_to_delete.add(label_to)
                print(f"(1) Inferred {label_to} is at {known_locations[label_to]} as it is {relative_locations[label_to][label_from]} from {label_from} which is at {known_locations[label_from]}")
                something_happened = True
                break

            # TODO: Inference (3)
            if label_from not in relative_locations.keys():
                continue
            for transitive_from in relative_locations[label_from].keys():
                if transitive_from not in relative_locations[label_to].keys() and transitive_from != label_to:
                    vector = relative_locations[label_to][label_from] + relative_locations[label_from][transitive_from]
                    relative_locations_to_add.append((label_to, transitive_from, vector))
                    print(f"(2) Inferred {label_to} is at {vector} relative to {transitive_from} as it is {relative_locations[label_from][transitive_from]} relative to {label_from} which is {relative_locations[label_from][label_to]} relative to {label_to}")
                    something_happened = True
    for entry in entries_to_delete:
        del(relative_locations[entry])
    for relative_location in relative_locations_to_add:
        add_relative_loc(*relative_location)

    midpoints_to_remove = []
    for midpoint in midpoints:
        # Inference (2)
        if midpoint[0] in known_locations and midpoint[1] in known_locations:
            known_locations[midpoint[2]] =  known_locations[midpoint[1]] + 2 * (known_locations[midpoint[0]] - known_locations[midpoint[1]])
            print(f"(3.1) Inferred {midpoint[2]} is at {known_locations[midpoint[2]]} as {midpoint[0]}, which is at {known_locations[midpoint[0]]} is equidistant from it and {midpoint[1]} which is at {known_locations[midpoint[1]]}")
            something_happened = True
            midpoints_to_remove.append(midpoint)
        elif midpoint[0] in known_locations and midpoint[2] in known_locations:
            known_locations[midpoint[1]] =  known_locations[midpoint[2]] + 2 * (known_locations[midpoint[0]] - known_locations[midpoint[2]])
            print(f"(3.2) Inferred {midpoint[1]} is at {known_locations[midpoint[1]]} as {midpoint[0]}, which is at {known_locations[midpoint[0]]} is equidistant from it and {midpoint[2]} which is at {known_locations[midpoint[2]]}")
            something_happened = True
            midpoints_to_remove.append(midpoint)
        elif midpoint[1] in known_locations and midpoint[2] in known_locations:
            known_locations[midpoint[0]] = (known_locations[midpoint[1]] + known_locations[midpoint[2]]) / 2
            print(f"(3.3) Inferred {midpoint[0]} is at {known_locations[midpoint[0]]} as it is the midpoint of {midpoint[1]}, which is at {known_locations[midpoint[1]]} and {midpoint[2]} which is at {known_locations[midpoint[2]]}")
            something_happened = True
            midpoints_to_remove.append(midpoint)

        # Inference (4)
        elif midpoint[0] in relative_locations:
            if midpoint[1] in relative_locations[midpoint[0]].keys() and midpoint[2] not in relative_locations[midpoint[0]].keys():
                add_relative_loc(midpoint[2], midpoint[0], relative_locations[midpoint[0]][midpoint[1]])
                print(f"(4.1) Inferred {midpoint[2]} is at {relative_locations[midpoint[2]][midpoint[0]]} relative to {midpoint[0]}, as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint[0]} is at {relative_locations[midpoint[0]][midpoint[1]]} relative to {midpoint[1]}")
                something_happened = True

            elif midpoint[2] in relative_locations[midpoint[0]].keys() and midpoint[1] not in relative_locations[midpoint[0]].keys():
                add_relative_loc(midpoint[1], midpoint[0], relative_locations[midpoint[0]][midpoint[2]])
                print(f"(4.2) Inferred {midpoint[1]} is at {relative_locations[midpoint[1]][midpoint[0]]} relative to {midpoint[0]}, as {midpoint[0]} is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint[0]} is at {relative_locations[midpoint[0]][midpoint[2]]} relative to {midpoint[2]}")
                something_happened = True
        elif midpoint[1] in relative_locations:
            if midpoint[2] in relative_locations[midpoint[1]].keys() and midpoint[0] not in relative_locations[midpoint[1]].keys():
                add_relative_loc(midpoint[0], midpoint[2], relative_locations[midpoint[1]][midpoint[2]] / 2)
                print(f"(4.3) Inferred {midpoint[0]} is at {relative_locations[midpoint[0]][midpoint[2]]} relative to {midpoint[2]} as it is the midpoint of {midpoint[1]} and {midpoint[2]} and {midpoint[1]} is at {relative_locations[midpoint[1]][midpoint[2]]} relative to {midpoint[2]}")
                something_happened = True

    for midpoint_to_remove in midpoints_to_remove:
        midpoints.remove(midpoint_to_remove)

    if not something_happened:
        print("WEE WOO WEE WOO!\nWe are stuck")
        print(f"{len(known_locations)} / {len(labels)} labels known")
        print(f"{known_locations=}")
        print(f"{relative_locations=}")
        print(f"{midpoints=}")
        break

print(f"SHOVEL is at {known_locations["SHOVEL"]}")
print(f"X is at {known_locations["X"]}")