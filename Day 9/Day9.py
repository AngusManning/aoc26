GRID_OFFSETS = [[-1,0], [0,1], [1,0], [0,-1]]
def get_neighbour_coords(coord_from, direction, grid):
    offset = GRID_OFFSETS[direction]
    target = [coord_from[i] + offset[i] for i in range(2)]

    if target[0] < 0 or target[0] >= len(grid) or target[1] < 0 or target[1] >= len(grid[0]):
        return None
    else:
        return target

def spread_traces(coord_from, connections):
    def spread_trace(direction):
        target = get_neighbour_coords(coord_from, direction, grid)
        if target is None:
            return
        connections[target[0]][target[1]][(direction + 2) % 4] = present

    for i in range(4):
        present = connections[coord_from[0]][coord_from[1]][i]
        if present != None:
            spread_trace(i)

def connect(coord_from, connections, loops):
    def connect_direction(direction):
        target = get_neighbour_coords(coord_from, direction, grid)
        if target is None:
            return

        a = loops[coord_from[0]][coord_from[1]]
        b = loops[target[0]][target[1]]
        if a == b:
            return
        old_index = max(a, b)
        new_index = min(a, b)

        for i in range(len(loops)):
            for j in range(len(loops[0])):
                if loops[i][j] == old_index:
                    loops[i][j] = new_index
    for i in range(4):
        if connections[coord_from[0]][coord_from[1]][i]:
            connect_direction(i)


def find_loop(i, j, loops):
    loop_index = loops[i][j]
    if loops[i][j] == i * len(loops[0]) + j:
        return loops[i][j]
    else:
        loops[i][j] = find_loop(loop_index // len(loops[0]), loop_index % len(loops[0]), loops)
        return loops[i][j]

def deduce_traces(grid, connections, loops, part_two_deductions):
    # Array marking if a given trace has already been handled
    processed = [[False] * len(grid[0]) for x in range(len(grid))]

    # print("\n".join(map(str, loops)))
    # if part_two_deductions:
    #     for i in range(len(grid)):
    #         for j in range(len(grid[0])):
    #             connect([i,j], connections, loops)

    something_happened = True
    while something_happened:
        something_happened = False
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if processed[i][j]:
                    continue
                spread_traces([i,j], connections)
                connect([i,j], connections, loops)
                if grid[i][j] != '.':
                    if grid[i][j] == '#':
                        loops[i][j] = 0
                    processed[i][j] = True
                    something_happened = True
                else:
                    if part_two_deductions:
                        loop_index = find_loop(i, j, loops)
                        for direction in range(4):
                            if connections[i][j][direction] is None:
                                target = get_neighbour_coords([i, j], direction, grid)
                                last_connection = False
                                if loop_index == 0:
                                    last_connection = True
                                    for row in loops:
                                        for index in row:
                                            if index != 0:
                                                last_connection = False
                                                break
                                        if last_connection == False:
                                            break
                                if loop_index == find_loop(target[0], target[1], loops) and not last_connection:
                                    connections[i][j][direction] = False
                                    something_happened = True
                    false_count = 0
                    true_count = 0
                    for connection in connections[i][j]:
                        if connection is None:
                            continue
                        elif connection:
                            true_count += 1
                        else:
                            false_count += 1

                    if true_count == 2:
                        something_happened = True
                        for direction in range(4):
                            if connections[i][j][direction] is None:
                                connections[i][j][direction] = False
                    elif false_count == 2:
                        something_happened = True
                        for direction in range(4):
                            if connections[i][j][direction] is None:
                                connections[i][j][direction] = True

                    match connections[i][j]:
                        case [False, False, False, False]:
                            grid[i][j] = '#'
                        case [True, False, True, False]:
                            grid[i][j] = '|'
                        case [False, True, False, True]:
                            grid[i][j] = '-'
                        case [False, True, True, False]:
                            grid[i][j] = 'F'
                        case [False, False, True, True]:
                            grid[i][j] = '7'
                        case [True, True, False, False]:
                            grid[i][j] = 'L'
                        case [True, False, False, True]:
                            grid[i][j] = 'J'

def print_grid(grid):
    for row in grid:
        row = "".join(row)
        row = row.replace("L", "└")
        row = row.replace("|", "│")
        row = row.replace("J", "┘")
        row = row.replace("-", "─")
        row = row.replace("7", "┐")
        row = row.replace("F", "┌")
        print(row)

def print_connections(connections):
    for row in connections:
        line = ""
        for trace in row:
            if trace[0]:
                if trace[1]:
                    line += "└"
                elif trace[2]:
                    line += "│"
                elif trace[3]:
                    line += "┘"
                else:
                    line += "╵"
            elif trace[1]:
                if trace[2]:
                    line += "┌"
                elif trace[3]:
                    line += "─"
                else:
                    line += "╶"
            elif trace[2]:
                if trace[3]:
                    line += "┐"
                else:
                    line += "╷"
            elif trace[3]:
                line += "╴"
            elif trace == [False, False, False, False]:
                line += " "
            else:
                line += "?"
        print(line)

def print_time(grid):
    time = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            position_factor = 1 + i + 1000 * j
            match grid[i][j]:
                case '|':
                    time += 2 * position_factor
                case '-':
                    time += 3 * position_factor
                case 'F':
                    time += 5 * position_factor
                case '7':
                    time += 7 * position_factor
                case 'L':
                    time += 11 * position_factor
                case 'J':
                    time += 13 * position_factor
    return time

if __name__ == '__main__':
    file = open("Input.txt")
    # file = open("Test.txt")

    # Array of traces
    grid = []
    # Array of connections [[[up, right, down, left]]] - boolean or unknown (None)
    connections = []

    # Read in the file
    for row in file:
        row = row.removesuffix("\n")
        grid_row = []
        connections_row = []
        for trace in row:
            grid_row.append(trace)
            match trace:
                case '#':
                    connections_row.append([False, False, False, False])
                case '.':
                    connections_row.append([None, None, None, None])
                case '|':
                    connections_row.append([True, False, True, False])
                case '-':
                    connections_row.append([False, True, False, True])
                case 'F':
                    connections_row.append([False, True, True, False])
                case '7':
                    connections_row.append([False, False, True, True])
                case 'L':
                    connections_row.append([True, True, False, False])
                case 'J':
                    connections_row.append([True, False, False, True])

        grid.append(grid_row)
        connections.append(connections_row)

    # Mark all edges as unconnected
    for row in connections:
        row[0][3] = False
        row[-1][1] = False

    for i in range(len(grid[0])):
        connections[0][i][0] = False
        connections[-1][i][2] = False

    loops = [[i * len(grid[0]) + j for j in range(len(grid[0]))] for i in range(len(grid))]

    deduce_traces(grid, connections, loops, False)

    print_connections(connections)
    print(f"\n{print_time(grid)=}")

    deduce_traces(grid, connections, loops, True)

    print_grid(grid)
    print(f"\n{print_time(grid)=}")

