#!/usr/bin/env python3
import sys
from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
# from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from z3 import Solver, BitVec, Distinct, Int, Sum, sat, Optimize #pip install z3-solver
# from frozendict import frozendict 
# from networkx import networkx as nx  
# import sympy as sym
# from intervaltree import IntervalTree
# from shapely import Polygon  # pip install shapely
from astar import find_path # pip install astar

# import pprint
# from functools import cache
# import numpy as np
# import re

# Itertools Functions:
# product('ABCD', repeat=2)                   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD
# permutations('ABCD', 2)                     AB AC AD BA BC BD CA CB CD DA DB DC
# combinations('ABCD', 2)                     AB AC AD BC BD CD
# combinations_with_replacement('ABCD', 2)    AA AB AC AD BB BC BD CC CD DD

directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]


answer = 1
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])
    
def get_positions(grid: list[str], target: str) -> tuple[tuple]:
    result = []
    for r in range(len(grid)):
            for c, ch in enumerate(grid[r]):
                if ch == target:
                    result.append((r, c))
    return tuple(result)

def make_get_moves(grid: list[str]):
    def move_func(positions: tuple[tuple]) -> list[tuple[tuple]]:
        answer = []
        for dr, dc in directions:
            new_pt = []
            for r, c in positions:
                new_r, new_c = r + dr, c + dc 
                if grid[new_r][new_c] == '#':
                    new_pt.append((r, c))
                else:
                    new_pt.append((new_r, new_c))
            answer.append(tuple(new_pt))
        return answer
    return move_func

def make_est_func(grid: list[str], end_points: tuple[tuple]):
    # Get the shortest distance to get to the shelter
    dist_dict = {}
    for r, c in end_points:
        queue = deque()
        queue.append((r, c, 0))
        dist_dict[(r, c)] = 0 
        while len(queue) > 0:
            row, col, dist = queue.popleft()
            for dr, dc in directions:
                new_r, new_c = row + dr, col + dc 
                if (new_r, new_c) in dist_dict:
                    continue 
                if grid[new_r][new_c] == '#':
                    continue 
                dist_dict[(new_r, new_c)] = dist + 1
                queue.append((new_r, new_c, dist + 1))

    # Make a function to guess distance
    def est_func(current_point: tuple[tuple], _: tuple[tuple]) -> int:
        return max(dist_dict[pt] for pt in current_point)
    
    return est_func

def process_zone(grid: list[str]) -> int:
    start = get_positions(grid, '@')
    end = get_positions(grid, 'S')
    neighbor_func = make_get_moves(grid)
    est_func = make_est_func(grid, end)

    path = find_path(start, end, neighbor_func, heuristic_cost_estimate_fnct=est_func)
    return(len(list(path)) - 1)

zone_start = 0
answer = 1
for i, line in enumerate(lines):
    if line == "":
        answer *= process_zone(lines[zone_start:i])
        print(answer)
        zone_start = i + 1

answer *= process_zone(lines[zone_start:]) # Get the last zone         
    
print("Part 2:", answer)


# 3888716832 (too high)