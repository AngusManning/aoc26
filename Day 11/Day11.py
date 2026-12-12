import re
import time

start_time = time.time()

debug_print = False

instructions = open("Input.txt").readlines()
# instructions = open("Test.txt").readlines()

gt_re = re.compile(r"if acc > (-?[0-9]+)")
lt_re = re.compile(r"if acc < (-?[0-9]+)")
add_re = re.compile(r"acc = (acc|-?[0-9]+) \+ (acc|-?[0-9]+)")
sub_re = re.compile(r"acc = (acc|-?[0-9]+) - (acc|-?[0-9]+)")

acc = 2026

for instruction in instructions:
    match = gt_re.search(instruction)
    if match:
        if not acc > int(match.group(1)):
            if debug_print: print(f"{acc} !> {match.group(1)}")
            continue
        if debug_print: print(f"{acc} > {match.group(1)}")
    match = lt_re.search(instruction)
    if match and not (acc < int(match.group(1))):
        if not acc < int(match.group(1)):
            if debug_print: print(f"{acc} !< {match.group(1)}")
            continue
        if debug_print: print(f"{acc} < {match.group(1)}")

    match = add_re.match(instruction)
    if match:
        if match.group(1) == "acc":
            if debug_print: print(f"acc: {acc} + {match.group(2)} = {acc + int(match.group(2))}")
            acc += int(match.group(2))
        else:
            if debug_print: print(f"{match.group(1)} + acc: {acc} = {acc + int(match.group(1))}")
            acc += int(match.group(1))

    match = sub_re.match(instruction)
    if match:
        if match.group(1) == "acc":
            if debug_print: print(f"acc: {acc} - {match.group(2)} = {acc - int(match.group(2))}")
            acc -= int(match.group(2))
        else:
            if debug_print: print(f"{match.group(1)} - acc: {acc} = {int(match.group(1)) - acc}")
            acc = int(match.group(1)) - acc

print(f"Part one: {acc}")

if debug_print: print("\n\n##### PART TWO #####\n\n")

valid = [(2026,2026)]

instructions.reverse()

index = 1

for instruction in instructions:
    if debug_print: print(f"line {index} of {len(instructions)}")
    index += 1
    add_match = add_re.match(instruction)
    sub_match = sub_re.match(instruction)
    gt_match = gt_re.search(instruction)
    lt_match = lt_re.search(instruction)
    # calculate the values if the instruction is and is not taken
    # check values against
    # Values --> ranges
    temp_valid = []
    for range in valid:
        if_taken = None
        if add_match:
            if add_match.group(1) == "acc":
                if_taken = (range[0] - int(add_match.group(2)), range[1] - int(add_match.group(2)))
            else:
                if_taken = (range[0] - int(add_match.group(1)), range[1] - int(add_match.group(1)))

        if sub_match:
            if sub_match.group(1) == "acc":
                if_taken = (range[0] + int(sub_match.group(2)), range[0] + int(sub_match.group(1)))
            else:
                if_taken = (int(sub_match.group(1)) - range[1], int(sub_match.group(1)) - range[0])

        has_conditional = False

        if gt_match:
            has_conditional = True
            threshold = int(gt_match.group(1))

            #if_taken:
            # if threshold under range - all valid
            # if threshold in range - becomes lower bound
            # if threshold above range - none valid
            if if_taken[0] > threshold:
                temp_valid.append(if_taken)
            elif if_taken[1] > threshold:
                temp_valid.append((threshold + 1, if_taken[1]))

            #not taken:
            # if threshold over range - all valid
            # if threshold in range - becomes upper bound
            # if threshold above range - none valid
            if range[1] <= threshold:
                temp_valid.append(range)
            elif range[0] <= threshold:
                temp_valid.append((range[0], threshold))

        if lt_match:
            has_conditional = True
            threshold = int(lt_match.group(1))

            # if_taken:
            # if threshold over range - all valid
            # if threshold in range - becomes lower bound
            # if threshold below range - none valid
            if if_taken[1] < threshold:
                temp_valid.append(if_taken)
            elif if_taken[0] < threshold:
                temp_valid.append((if_taken[0], threshold - 1))

            # not taken:
            # if threshold under range - all valid
            # if threshold in range - becomes upper bound
            # if threshold above range - none valid
            if range[0] >= threshold:
                temp_valid.append(range)
            elif range[1] >= threshold:
                temp_valid.append((threshold, range[1]))

        if not has_conditional:
            temp_valid.append(if_taken)

    temp_valid.sort(key=(lambda x: x[0]))
    valid = []

    range_a = temp_valid.pop(0)

    while len(temp_valid) > 0:
        range_b = temp_valid.pop(0)
        if range_a[1] + 1 >= range_b[0]:
            if debug_print: print(f"{range_a} - {range_b}")
            range_a = (range_a[0], range_b[1])
            if debug_print: print(range_a)
        else:
            valid.append(range_a)
            range_a = range_b

    valid.append(range_a)

if debug_print: print(f"{valid=}")

count = 0
for range in valid:
    count += range[1] - range[0] + 1

print(f"Part two: {count}")

length = time.time() - start_time
print(f"Execution time: {length:.2}s")