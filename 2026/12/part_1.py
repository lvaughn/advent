#!/usr/bin/env python3
import sys
from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from z3 import Solver, BitVec, Distinct, Int, Sum, sat, Optimize #pip install z3-solver
# from frozendict import frozendict 
import networkx as nx  
# import sympy as sym
# from intervaltree import IntervalTree
# from shapely import Polygon  # pip install shapely
# from astar import find_path # pip install astar


# import pprint
from functools import cache
# import numpy as np
# import re

# Itertools Functions:
# product('ABCD', repeat=2)                   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD
# permutations('ABCD', 2)                     AB AC AD BA BC BD CA CB CD DA DB DC
# combinations('ABCD', 2)                     AB AC AD BC BD CD
# combinations_with_replacement('ABCD', 2)    AA AB AC AD BB BC BD CC CD DD

directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

RoomPaths = namedtuple('RoomPaths', ['n_entrances', 'path_lengths'])

answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

recursive_rooms = {}
mundane_rooms = {}

def get_mundane_dist(room: list[str], start: tuple, end: tuple) -> int:
    queue = deque([(start, 0)])
    visited = set()
    visited.add(start)
    n_cols = len(room[0])
    n_rows = len(room)
    while len(queue) > 0:
        loc, dist = queue.popleft()
        if loc == end:
            return dist 
        for dr, dc in directions:
            new_r, new_c = loc[0] + dr, loc[1] + dc 
            if new_r < 0 or new_r >= n_rows or new_c < 0 or new_c >= n_cols:
                continue 
            if room[new_r][new_c] != '.':
                continue 
            new_loc = (new_r, new_c)
            if new_loc not in visited:
                visited.add(new_loc)
                queue.append((new_loc, dist + 1))
    return -1

@cache
def get_mundane_room(room_id: str) -> RoomPaths:
    room = mundane_rooms[room_id]
    room_size = len(room[0])
    start_point = room_size // 2
    
    assert room[0][start_point] == '.' and room[-1][start_point] == '.'
    assert room[start_point][0] == '.' and room[start_point][-1] == '.'
    
    paths = defaultdict(lambda: defaultdict(list))
    locations = {
        'L0': (start_point, 0),
        'T0': (0, start_point),
        'R0': (start_point, room_size - 1),
        'B0': (room_size - 1, start_point)
    }
    
    for start, end in combinations(locations.keys(), 2): 
        dist = get_mundane_dist(room, locations[start], locations[end])
        if dist > 0:
            paths[start][end] = dist
            paths[end][start] = dist
    return RoomPaths(1, paths)
        
@cache
def get_room_paths(room_id: str, recursion_level: int) -> RoomPaths:
    indent = " " * (16 - 2*recursion_level)
    # print(f"{indent}Starting {room_id}:{recursion_level}")
    
    if recursion_level == 0:
        return get_mundane_room(room_id) 
    
    room = recursive_rooms[room_id]
    
    n_rows = len(room)
    n_cols = len(room[0])
    
    assert n_rows == n_cols
    
    G = nx.Graph()
    
    # Add the rooms
    sub_room_entrances = None
    for row in range(n_rows):
        for col in range(n_cols):
            sub_room = get_room_paths(room[row][col], recursion_level - 1)
            sub_room_entrances = sub_room.n_entrances
            rm_id = f"SubRoom_R{row}_C{col}" 
            # print(f"{indent}Adding sub room {rm_id} type {room[row][col]}")
            side_ids = []
            for side in ['T', 'R', 'B', 'L']:
                side_ids.extend([f"{side}{n}" for n in range(sub_room_entrances)])
            # print(f"{indent}Side IDs: {side_ids}")
            G.add_nodes_from(f"{rm_id}_{side_id}" for side_id in side_ids)
            for i, start in enumerate(side_ids[:-1]):
                for end in side_ids[i+1:]:
                    if start in sub_room.path_lengths and end in sub_room.path_lengths[start]:
                        # print(f"{indent}   Adding edge {rm_id}_{start} to {rm_id}_{end} weight={sub_room.path_lengths[start][end]}")
                        G.add_edge(f"{rm_id}_{start}", f"{rm_id}_{end}", weight=sub_room.path_lengths[start][end])
    
    # Add internal connections (weight = 1)
    for col in range(n_cols - 1):
        for row in range(n_rows):
            left_block = f"SubRoom_R{row}_C{col}"
            right_block = f"SubRoom_R{row}_C{col+1}"
            for i in range(sub_room_entrances):
                G.add_edge(f"{left_block}_R{i}", f"{right_block}_L{i}", weight=1)
                
    for row in range(n_rows - 1):
        for col in range(n_cols):
            top_block = f"SubRoom_R{row}_C{col}"
            bottom_block = f"SubRoom_R{row+1}_C{col}"
            for i in range(sub_room_entrances):
                G.add_edge(f"{top_block}_B{i}", f"{bottom_block}_T{i}", weight=1)
    
    # # Add external entrances (weight = 0)
    # for col in range(n_cols):
    #     top_block = f"SubRoom_R{0}_C{col}"
    #     bottom_block = f"SubRoom_R{n_rows-1}_C{col}"
    #     for i in range(sub_room_entrances):
    #         G.add_edge(f"T{col*sub_room_entrances+i}", f"{top_block}_T{i}", weight=0)
    #         G.add_edge(f"B{col*sub_room_entrances+i}", f"{bottom_block}_B{i}", weight=0)
            
    # for row in range(n_rows):
    #     left_block = f"SubRoom_R{row}_C{0}"
    #     right_block = f"SubRoom_R{row}_C{n_cols-1}"
    #     for i in range(sub_room_entrances):
    #         G.add_edge(f"L{row*sub_room_entrances+i}", f"{left_block}_L{i}", weight=0)
    #         G.add_edge(f"R{row*sub_room_entrances+i}", f"{right_block}_R{i}", weight=0)
    
    mid_point = n_cols // 2
    G.add_edge("T0", f"SubRoom_R{0}_C{mid_point}_T0", weight=0)
    G.add_edge("B0", f"SubRoom_R{n_rows - 1}_C{mid_point}_B0", weight=0)
    G.add_edge("L0", f"SubRoom_R{mid_point}_C{0}_L0", weight=0)
    G.add_edge("R0", f"SubRoom_R{mid_point}_C{n_cols - 1}_R0", weight=0)
    
    # Get the distances
    # distances = dict(nx.shortest_path_length(G, weight='weight'))
    paths = defaultdict(lambda: defaultdict(list))
    # print(indent, "distances", dict(distances))
    # print(indent, "L0", dict(nx.shortest_path_length(G, source="L0", weight='weight')))
    
    n_entrances = 1 # n_cols * sub_room_entrances
    entrance_ids = []
    for side in ['T', 'R', 'B', 'L']:
        entrance_ids.extend(f"{side}{i}" for i in range(n_entrances))
    for i, start in enumerate(entrance_ids[:-1]):    
        distances = dict(nx.shortest_path_length(G, source=start, weight='weight'))
        for end in entrance_ids[i+1:]:
            if end in distances:
                paths[start][end] = paths[end][start] = distances[end]
    
    # print(f"{indent}Finishing {room_id}:{recursion_level}")
    return RoomPaths(n_entrances, paths)
    
# Load the rooms
current_room = None
start_row = None
lines.append("")
for row, l in enumerate(lines):
    if l.startswith("Room"):
        current_room = l[6]
        continue
    
    if len(l) == 0:
        if start_row != None:
            room = lines[start_row:row]
            if current_room not in recursive_rooms:
                recursive_rooms[current_room] = room
            elif current_room not in mundane_rooms:
                mundane_rooms[current_room] = room 
        start_row = None
    else:
        if start_row is None:
            start_row = row 
    
distances = get_room_paths('T', 9)
print("Part 1:", distances.path_lengths['L0']['R0'])
