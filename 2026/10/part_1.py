#!/usr/bin/env python3
import sys
from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
# from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from z3 import Solver, BitVec, Distinct, Int, Sum, sat, Optimize #pip install z3-solver
from frozendict import frozendict 
# from networkx import networkx as nx  
# import sympy as sym
# from intervaltree import IntervalTree
# from shapely import Polygon  # pip install shapely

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

def find_shelter(grid, r, c) -> int:
    queue = deque()
    queue.append((r, c, 0))
    visited = {(r, c)}
    while len(queue) > 0:
        row, col, dist = queue.popleft()
        ch = grid[row][col]
        assert ch != '#'
        if ch == 'S':
            return dist 
        for dr, dc in directions:
            new_r, new_c = row + dr, col + dc 
            if grid[new_r][new_c] == '#' or (new_r, new_c) in visited:
                continue 
            visited.add((new_r, new_c))
            queue.append((new_r, new_c, dist + 1))
    
    assert False 

def process_zone(grid: list[str]) -> int:
    result = 0
    for r in range(len(grid)):
        for c, ch in enumerate(grid[r]):
            if ch == '@':
                result += find_shelter(grid, r, c)
                
    return result 

zone_start = 0
for i, line in enumerate(lines):
    if line == "":
        answer *= process_zone(lines[zone_start:i])
        zone_start = i + 1

answer *= process_zone(lines[zone_start:]) # Get the last zone         
    


print("Part 1:", answer)
