import heapq
import time
from functools import total_ordering

import numpy as np
from queue import PriorityQueue


def find_minimum_instructions(grid):
    # Find the location of each robot
    robots = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '@':
                robots.append((i, j))
                grid[i][j] = '.'

    #This is not actually a BFS!
    def bfs(row, col):
        # Return a large number if the move is impossible
        if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
            return 9999999
        # If we are on a shelter, no more moves are needed, return 0
        elif grid[row][col] == 'S':
            return 0
        # Return a large number if we are not on a path
        elif grid[row][col] != '.':
            return 9999999
        # Mark the current location to prevent searching backwards and bfs neighbours, returning the minimum
        grid[row][col] = "X"
        return  1 + min(bfs(row - 1, col), bfs(row + 1, col), bfs(row, col - 1), bfs(row, col + 1))

    # Use a breadth first search to find the minimum moves for each robot
    min_instructions = 0
    for robot in robots:
        min_instructions += bfs(*robot)
    return min_instructions

def find_minimum_broadcasts(grid):
    # Find the location of each robot
    robots = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '@':
                robots.append(np.array((i, j), dtype=int))
                grid[i][j] = '.'

    # Find the location of each robot's shelter via bfs
    # shelters = []
    #
    # def bfs(row, col):
    #     # Return None if the move is impossible
    #     if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
    #         return None
    #     # If we are on a shelter, return the coords
    #     elif grid[row][col] == 'S':
    #         return np.array((row, col), dtype=int)
    #     # Return None if we are not on a path
    #     elif grid[row][col] != '.':
    #         return None
    #     # Mark the current location to prevent searching backwards and bfs neighbours
    #     grid[row][col] = "X"
    #     coords = [bfs(row - 1, col), bfs(row + 1, col), bfs(row, col - 1), bfs(row, col + 1)]
    #     for coord in coords:
    #         if coord is not None:
    #             return coord
    #     return None
    #
    # for robot in robots:
    #     shelters.append(bfs(robot[0], robot[1]))

    # Generate grid of distances
    distance_grid = np.full((len(grid), len(grid[0])), -1, dtype=int)

    def fill_distances(row, col, distance):
        if distance_grid[row, col] != -1 or grid[row][col] == '#':
            return
        else:
            distance_grid[row, col] = distance
            fill_distances(row - 1, col, distance + 1)
            fill_distances(row + 1, col, distance + 1)
            fill_distances(row, col - 1, distance + 1)
            fill_distances(row, col + 1, distance + 1)

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 'S':
                fill_distances(i, j, 0)

    for row in distance_grid:
        print(" ".join(["{:5d}".format(x) for x in row]))

    # Class to hold details for a search state
    @total_ordering
    class State:
        moves = 0
        remaining = 0
        locations = []

        def __init__(self, moves, locations):
            self.moves = moves
            self.locations = locations

            distances = []
            for i in range(len(locations)):
                # distances.append(np.abs((locations[i] - shelters[i])).sum())
                distances.append(distance_grid[locations[i][0]][locations[i][1]])
            self.remaining = max(distances)

        def get_score(self):
            return self.moves + self.remaining

        def __lt__(self, other):
            return self.get_score() < other.get_score()

        def __eq__(self, other):
            return self.get_score() == other.get_score

    # A* search to find the minimum number of broadcasts
    #   Each state
    #   Initialise priority queue with starting state
    #   Repeatedly add
    priority_queue = [State(0, robots)]
    offsets = [np.array([-1, 0]), np.array([1, 0]), np.array([0, -1]), np.array([0, 1])]
    visited = set()

    moves = -1

    while len(priority_queue) > 0:
        current_state = heapq.heappop(priority_queue)
        # if str(current_state.locations) in visited:
        #     continue
        # visited.add(str(current_state.locations))
        # print(current_state.remaining + current_state.moves)
        if current_state.moves > moves:
            moves = current_state.moves
            print(moves)
        if current_state.remaining == 0:
            return current_state.moves

        for offset in offsets:
            new_locations = []
            for robot in current_state.locations:
                new_location = robot + offset
                if grid[new_location[0]][new_location[1]] == '#':
                    new_locations.append(robot)
                else:
                    new_locations.append(new_location)
            if str(new_locations) in visited:
                continue
            visited.add(str(new_locations))
            heapq.heappush(priority_queue, State(current_state.moves + 1, new_locations))

    return None

def parse_grids(file):
    grids = []
    grid = []

    for line in file:
        line = line.removesuffix("\n")
        if line == "":
            grids.append(grid)
            grid = []
        else:
            grid.append(list(line))
    grids.append(grid)

    return grids

if __name__ == '__main__':
    start_time = time.time()
    grids = parse_grids(open("Input.txt"))
    # grids = parse_grids(open("Test.txt"))

    part_1 = 1

    index = 1
    for grid in grids:
        min_instructions = find_minimum_instructions(grid)
        print(f"Grid {index}: {min_instructions}")
        part_1 *= min_instructions
        index += 1

    print(f"Part one: {part_1}")

    grids = parse_grids(open("Input.txt"))
    # grids = parse_grids(open("Test.txt"))

    part_2 = 1

    index = 1
    # for grid in grids:
    #     min_broadcasts = find_minimum_broadcasts(grid)
    #     print(f"Grid {index}: {min_broadcasts}")
    #     part_2 *= min_broadcasts
    #     index += 1

    i = 1

    print(f"Grid {i}: {find_minimum_broadcasts(grids[i])}")

    print(f"Part two: {part_2}")

    length = time.time() - start_time
    print(f"{length=}")
