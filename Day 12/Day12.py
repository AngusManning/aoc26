import heapq
import re
import numpy as np

file = open("Input.txt")
# file = open("Test.txt")

# Parse in the room data from the input

recursive_rooms = {}
mundane_rooms = {}

room_name_re = re.compile(r"Room \"(.)\":")

room_name = None
recursive_flag = False
recursive_room = []
mundane_room = []
room_size = None

for line in file:
    line = line.removesuffix("\n")
    match = room_name_re.match(line)
    if match:
        if room_name is not None:
            if room_size is None:
                room_size = len(mundane_room)
            recursive_rooms[room_name] = np.array(recursive_room)
            recursive_room = []
            mundane_rooms[room_name] = np.array(mundane_room)
            mundane_room = []
        room_name = match.group(1)[0]
    elif line == "":
        recursive_flag = not recursive_flag
    elif recursive_flag:
        recursive_room.append(list(line))
    else:
        mundane_room.append(list(line))

recursive_rooms[room_name] = np.array(recursive_room)
recursive_room = []
mundane_rooms[room_name] = np.array(mundane_room)
mundane_room = []

# Convert mundane rooms into room graphs
# A room graph is stored as a dictionary of {edge_point : {other_edge_point : distance}}

edge_nodes = [(room_size // 2, 0), (0, room_size // 2), (room_size // 2, room_size - 1), (room_size - 1, room_size // 2)]
OFFSETS = [np.array((-1, 0), dtype=int), np.array((1, 0), dtype=int), np.array((0, -1), dtype=int), np.array((0, 1), dtype=int)]

room_graphs = {}

for room_name in mundane_rooms.keys():
    room = mundane_rooms[room_name]
    room_graph = {}
    for node_from in edge_nodes:
        visited = np.zeros_like(room, dtype=bool)
        visited[node_from] = True
        distances = np.full_like(room, -1, dtype=int)
        distances[node_from] = 0
        to_visit = [node_from]
        while len(to_visit) > 0:
            current = to_visit.pop(0)
            for offset in OFFSETS:
                neighbour = tuple(np.array(current) + offset)
                if neighbour[0] < 0 or neighbour[0] >= room_size or neighbour[1] < 0 or neighbour[1] >= room_size:
                    continue
                if room[neighbour] == '.' and not visited[neighbour]:
                    distances[neighbour] = distances[current] + 1
                    to_visit.append(neighbour)
                    visited[neighbour] = True

        arcs = {}
        for node_to in edge_nodes:
            if node_from == node_to:
                continue
            arc_length = distances[node_to].item()
            if arc_length != -1:
                arcs[node_to] = arc_length

        if len(arcs.keys()) > 0:
            room_graph[node_from] = arcs
    room_graphs[room_name] = room_graph

# For each layer of recursion, generate room graphs for each room
recursive_room_size = room_size
for i in range(9):
    new_room_graphs = {}
    for room_name in recursive_rooms.keys():
        print(room_name)
        # Create an internal graph for the room by stitching together all the smaller room graphs according to the recursive room layout
        recursive_room = recursive_rooms[room_name]
        internal_graph = {}
        for row in range(room_size):
            for col in range(room_size):
                room_part = room_graphs[recursive_room[row][col]]
                if row == 0 and col == 0:
                    internal_graph = room_graphs[recursive_room[row][col]].copy()
                    continue
                part_offset = (recursive_room_size * row, recursive_room_size * col)
                for node_from in room_part.keys():
                    arcs = room_part[node_from]
                    node_from = tuple([node_from[x] + part_offset[x] for x in range(2)])
                    internal_graph[node_from] = {}
                    for node_to in arcs.keys():
                        distance = arcs[node_to]
                        node_to = tuple([node_to[x] + part_offset[x] for x in range(2)])
                        internal_graph[node_from][node_to] = distance
                    above = (node_from[0] - 1, node_from[1])
                    if above in internal_graph.keys():
                        internal_graph[above][node_from] = 1
                        internal_graph[node_from][above] = 1
                    left = (node_from[0], node_from[1] - 1)
                    if left in internal_graph.keys():
                        internal_graph[left][node_from] = 1
                        internal_graph[node_from][left] = 1

        # Trim unnecessary detail from the graph (dead ends) - hopefully unnecessary

        # Calculate the distances between all edge nodes and use these to build the room graph for the room
        room_graph = {}
        for node_from in internal_graph.keys():
            if not(node_from[0] == 0 or node_from[1] == 0 or node_from[0] == recursive_room_size * room_size - 1 or node_from[1] == recursive_room_size * room_size - 1):
                continue
            distances = {}
            to_visit = [(node_from,0)]
            while len(to_visit) > 0:
                current = to_visit.pop(0)
                if current[0] in distances.keys():
                    continue
                distances.__setitem__(*current)
                # This is a terrible hack as it appears that sometimes two inner graphs are sewn together when there is no node on one end
                # I don't know why it does this, it shouldn't do this and it works on the test case, but if we ignore it we solve the problem anyway
                if current[0] not in internal_graph:
                    continue
                for neighbour in internal_graph[current[0]].keys():
                    if neighbour in distances.keys():
                        continue
                    to_visit.append((neighbour, internal_graph[current[0]][neighbour] + current[1]))
                to_visit.sort(key= lambda x: x[1])

            arcs = {}
            for node_to in distances:
                if node_to == node_from:
                    continue
                if not (node_to[0] == 0 or node_to[1] == 0 or node_to[0] == recursive_room_size * room_size - 1 or node_to[1] == recursive_room_size * room_size - 1):
                    continue
                arcs[node_to] = distances[node_to]

            if len(arcs.keys()) > 0:
                print(f"{node_from}: {arcs}")
                room_graph[node_from] = arcs

        new_room_graphs[room_name] = room_graph
        print(room_graph)
    room_graphs = new_room_graphs
    recursive_room_size = recursive_room_size * room_size
    print(f"#### Expansion {i + 1} done ####")

distances = []

for node_from in room_graphs['T'].keys():
    if node_from[1] != 0:
        continue
    for node_to in room_graphs['T'][node_from].keys():
        if node_to[1] == recursive_room_size - 1:
            distances.append(room_graphs['T'][node_from][node_to])

print(f"Min distance = {min(distances)}")