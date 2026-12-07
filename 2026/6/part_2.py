#!/usr/bin/env python3
import sys
from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
# from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from z3 import Solver, BitVec, Distinct, Int, Sum, sat, Optimize #pip install z3-solver
# from networkx import networkx as nx  
# import sympy as sym
# from intervaltree import IntervalTree
# from shapely import Polygon  # pip install shapely

# import pprint
# from functools import cache
import math 
import numpy as np
# import re

# Itertools Functions:
# product('ABCD', repeat=2)                   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD
# permutations('ABCD', 2)                     AB AC AD BA BC BD CA CB CD DA DB DC
# combinations('ABCD', 2)                     AB AC AD BC BD CD
# combinations_with_replacement('ABCD', 2)    AA AB AC AD BB BC BD CC CD DD

# directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

def test_grid(grid: np.ndarray):
    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.    
    # 
    # Returns the location of 2026 if the array can be lined up with those points
    grid_size = grid.shape[0]
    locations = {}      
    for row in range(grid_size):
        for col in range(grid_size):
            locations[grid[row, col]] = (row, col) 
            
    row_1, col_1 = locations[1]
    row_shift = 47 - row_1   
    col_shift = 30 - col_1
    
    row_2, col_2 = locations[2]
    if row_2 + row_shift != 29 or col_2 + col_shift != 59:
        return None 
    
    row_3, col_3 = locations[3]
    if row_3 + row_shift != 56 or col_3 + col_shift != 35:
        return None
    
    row_2026, col_2026 = locations[2026]
    return (row_shift + row_2026, col_shift + col_2026)
    

answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

connection_graph = defaultdict(list)
for l in lines:
    src, destinations = l.split('-')
    for dest in destinations.split(','):
        connection_graph[int(src)].append(int(dest))
        connection_graph[int(dest)].append(int(src))
        

corners = [node for node in connection_graph if len(connection_graph[node]) == 2]
edges = [node for node in connection_graph if len(connection_graph[node]) == 3]

# print(len(connection_graph))
# print(corners)
# print(edges) 

grid_size = int(math.sqrt(len(connection_graph)))
grid = np.zeros((grid_size, grid_size), dtype=int)

# Pick one corner at random, fill in the top row
grid[0, 0] = corners[0]
grid[0, 1] = connection_graph[corners[0]][0] # pick a random direction
visited = {corners[0], grid[0,1]}
col = 1
while col < 40:
    for node in connection_graph[grid[0, col]]:
        if (node in edges or node in corners) and node not in visited:
            grid[0, col + 1] = node
            visited.add(node)
            col += 1
            break 

# Fill in the left column        
row = 1
grid[1, 0] = connection_graph[corners[0]][1] # go the other direction down
visited.add(grid[1, 0])

while row < 40:
    for node in connection_graph[grid[row, 0]]:
        if (node in edges or node in corners) and node not in visited:
            grid[row+1, 0] = node
            visited.add(node)
            row += 1
            break         
        
# Fill in the rest of the grid
for col in range(grid_size - 1):
    for row in range(1, grid_size):
        grid[row, col + 1] = [n for n in connection_graph[grid[row, col]] if n not in visited][0]     
        visited.add(grid[row, col + 1]) 
  
# Get all 8 symetries of the square and test them
grid_90 = np.rot90(grid)
grid_180 = np.rot90(grid, k=2)
grid_270 = np.rot90(grid, k=-1)

grid_flip = np.flip(grid, axis=0)
grid_flip_90 = np.rot90(grid_flip)
grid_flip_180 = np.rot90(grid_flip, k=2)
grid_flip_270 = np.rot90(grid_flip, k=-1)

for g in [grid, grid_90, grid_180, grid_270, grid_flip, grid_flip_90, grid_flip_180, grid_flip_270]:
    result = test_grid(g)
    if result is not None:
        print(f"Part 2: {result[0]},{result[1]}")
