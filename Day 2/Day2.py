def waypoint_to_number(waypoint):
    match waypoint:
        case 'r':
            return 0
        case 'o':
            return 1
        case 'y':
            return 2
        case 'g':
            return 3
        case 'b':
            return 4
        case 'v':
            return 5

def number_to_waypoint(number):
    return "roygbv"[number]

def dist_between(position, instruction):
    position = waypoint_to_number(position)
    instruction = waypoint_to_number(instruction)

    if position < instruction:
        return instruction - position
    else:
        return instruction - position + 6

def calc_dist(program):
    distance = 0
    position = 'r'
    for instruction in program:
        distance += dist_between(position, instruction)
        position = instruction
    return distance

def max_dist(program):
    counts = [0] * 6
    for instruction in program:
        counts[waypoint_to_number(instruction)] += 1

    distance = counts[0] * 6
    position = "r"

    for i in range(5, 0, -1):
        if counts[i] != 0:
            distance += dist_between(position, number_to_waypoint(i))
            distance += (counts[i] - 1) * 6
            position = number_to_waypoint(i)

    return distance


program = open("Input.txt").readlines()[0]

print(f"{calc_dist(program)=}")

print(f"{max_dist(program)=}")

best_program = sorted(program, key= lambda x : 6 if x == 'r' else waypoint_to_number(x), reverse=True)

print(f"{calc_dist(best_program)=}")
