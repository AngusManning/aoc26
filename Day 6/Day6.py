import math
import numpy as np

def add_neighbour_entry(light_from, light_to, neighbour_dict):
    if light_from not in neighbour_dict:
        neighbour_dict[light_from] = [light_to]
    else:
        neighbour_dict[light_from].append(light_to)

# Read in file
file = open("Input.txt")
# file = open("Test.txt")

# PART ONE

#Create map of each light's neighbours
neighbours = {}
for line in file:
    line = line.removesuffix("\n").split("-")
    light_from = int(line[0])
    lights_to = list(map(int, line[1].split(",")))
    for light_to in lights_to:
        add_neighbour_entry(light_from, light_to, neighbours)
        add_neighbour_entry(light_to, light_from, neighbours)

print(neighbours)
print(len(neighbours))

#Initialise grid
size = math.sqrt(len(neighbours))
if size % 1 != 0:
    raise Exception("WEE WOO WEE WOO! - GRID IS NOT SQUARE")
size = int(size)
grid = [[0] * size for x in range(size)]

#Fill in top left
for light in neighbours.keys():
    if len(neighbours[light]) == 2:
        grid[0][0] = light
        grid[1][0] = neighbours[light][0]
        grid[0][1] = neighbours[light][1]

#Repeat until filled
for i in range(1, size * 2 - 2):
    # Fill in diagonal
    for j in range(i):
        if 1 + j >= size or i - j >= size:
            continue
        for light in neighbours:
            if light == grid[j][i - j - 1]:
                continue
            if grid[j][i - j] in neighbours[light] and grid[1 + j][i - j - 1] in neighbours[light]:
                grid[1 + j][i - j] = light
                break

    # Fill in edges
    if i <= size - 2:
        #Top
        candidates = neighbours[grid[0][i]]
        candidates.remove(grid[0][i - 1])
        candidates.remove(grid[1][i])
        grid[0][i + 1] = candidates[0]
        #Left
        candidates = neighbours[grid[i][0]]
        candidates.remove(grid[i - 1][0])
        candidates.remove(grid[i][1])
        grid[i + 1][0] = candidates[0]

    # print()
    # print("\n".join(map(str, grid)))

print(f"Centre: {grid[size // 2][size // 2]}")

# PART TWO

def solve(lhs, rhs):
    combined = np.column_stack((lhs, rhs)).astype(float)
    for i in range(rhs.shape[0]):
        combined[i] /= combined[i,i]
        for j in range(i + 1, rhs.shape[0]):
            combined[j] -= combined[j,i] * combined[i]

    for i in range(rhs.shape[0] - 1, 0, -1):
        for j in range(i - 1, -1, -1):
            combined[j] -= combined[i] * combined[j,i]

    return combined[:,-1]

def solve_affine(points_from, points_to):
    lhs_matrix = np.array([
        [points_from[0][0], points_from[0][1], 1, 0, 0, 0],
        [points_from[1][0], points_from[1][1], 1, 0, 0, 0],
        [points_from[2][0], points_from[2][1], 1, 0, 0, 0],
        [0, 0, 0, points_from[0][0], points_from[0][1], 1],
        [0, 0, 0, points_from[1][0], points_from[1][1], 1],
        [0, 0, 0, points_from[2][0], points_from[2][1], 1],
    ])

    rhs_matrix = np.array([points_to[0][0], points_to[1][0], points_to[2][0], points_to[0][1], points_to[1][1], points_to[2][1]])

    solution = solve(lhs_matrix, rhs_matrix)

    return solution.reshape((2,3))


def transform(coord, matrix):
    return matrix @ np.append(coord, [1])


coords = {}
for x in range(size):
    for y in range(size):
        coords[grid[x][y]] = [x, y]

# Equations:
# 1. a one_x + b one_y + c = 47
# 2. d one_x + e one_y + f = 30
# 3. a two_x + b two_y + c = 29
# 4. d two_x + e two_y + f = 59
# 5. a three_x + b three_y + c = 56
# 6. d three_x + e three_y + f = 35

answer = solve_affine([coords[1], coords[2], coords[3]], [[47, 30], [29, 59], [56, 35]])
transformation = answer.reshape((2,3))

print(f"1: {transform(np.array(coords[1]), transformation)}")
print(f"2: {transform(np.array(coords[2]), transformation)}")
print(f"3: {transform(np.array(coords[3]), transformation)}")
print(f"2026: {transform(np.array(coords[2026]), transformation)}")