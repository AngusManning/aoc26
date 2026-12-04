import numpy as np
import time

file = open("Input.txt")
# file = open("Test.txt")
forest = []

for line in file:
    line = line.removesuffix("\n")
    row = []
    for char in line:
        row.append(char == '#')
    forest.append(row)

forest = np.array(forest, np.bool, )

### PART ONE ###

squares = 0

for y in range(forest.shape[0]):
    trees = np.argwhere(forest[y]).squeeze()

    for i in range(trees.size - 1):
        for j in range(i + 1, trees.size):
            square_size = trees[j] - trees[i]
            if y + square_size < forest.shape[0]:
                if forest[y + square_size, trees[i]] and forest[y + square_size, trees[j]]:
                    squares += 1

print(f"{squares=}")

### PART TWO ###
start_time =  time.time()

trees = np.argwhere(forest)
# print(trees)

rotated_squares = 0

for i in range(trees.shape[0] - 1):
    for j in range(i + 1, trees.shape[0]):
        start = trees[i]
        end = trees[j]

        edge_vector = end - start

        if edge_vector[1] <= 0:
            continue

        perpendicular = np.array([edge_vector[1], -edge_vector[0]])

        corner_1 = tuple((start + perpendicular).tolist())
        corner_2 = tuple((end + perpendicular).tolist())

        if not(0 <= corner_1[0] < forest.shape[0] and 0 <= corner_1[1] < forest.shape[1]):
            continue

        if not forest[corner_1]:
            continue

        if not(0 <= corner_2[0] < forest.shape[0] and 0 <= corner_2[1] < forest.shape[1]):
            continue

        if not forest[corner_2]:
            continue

        rotated_squares += 1
        # print(f"{tuple(start.tolist())} {tuple(end.tolist())} {corner_1} {corner_2}")

print(f"{rotated_squares=}")

length = time.time() - start_time
print(f"{length=}")