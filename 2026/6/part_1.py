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
# import numpy as np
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
        connection_graph[src].append(dest)
        connection_graph[dest].append(src)
        
print(connection_graph['1'])
        
while len(connection_graph) > 1:
    to_remove = [node for node in connection_graph if len(connection_graph[node]) < 4]
    for node in to_remove:
        for dest in connection_graph[node]:
            if dest in connection_graph:
                connection_graph[dest].remove(node)
        del connection_graph[node]
    
answer = list(connection_graph.keys())[0]

print("Part 1:", answer)
