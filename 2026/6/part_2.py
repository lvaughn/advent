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

graph_size = int(math.sqrt(len(connection_graph)))
grid = np.zeros((graph_size, graph_size), dtype=int)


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
        
row = 1
grid[1, 0] = connection_graph[corners[0]][1] # go the other direction down
visited.add(grid[1, 0])
print(corners)

while row < 40:
    for node in connection_graph[grid[row, 0]]:
        if (node in edges or node in corners) and node not in visited:
            grid[row+1, 0] = node
            visited.add(node)
            row += 1
            break         
        
bottom_left_corner = grid[-1, 0]
grid[-1, 1] = [n for n in connection_graph[bottom_left_corner] if n not in visited][0]
col = 1
while col < 40:
    for node in connection_graph[grid[-1, col]]:
        if (node in edges or node in corners) and node not in visited:
            grid[-1, col + 1] = node
            visited.add(node)
            col += 1
            break 
        
for col in range(graph_size - 1):
    for row in range(1, graph_size - 1):
        grid[row, col + 1] = [n for n in connection_graph[grid[row, col]] if n not in visited][0]     
        visited.add(grid[row, col + 1]) 
  
locations = {}      
for row in range(graph_size):
    for col in range(graph_size):
        locations[grid[row, col]] = (row, col)
    
print(locations[1])
print(locations[2])
print(locations[3])
print(locations[2026])

#The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# Based on visual inspection:
row, col = locations[2026]
new_row = graph_size - row + 19
new_col = col + 26

print("Part 2:", new_row, new_col)
