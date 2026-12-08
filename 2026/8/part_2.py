#!/usr/bin/env python3
import sys
# from collections import Counter, defaultdict, deque, namedtuple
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


def get_position(position, blocks):
    i = 0
    while blocks[i+1][0] <= position:
        i += 1
    block = blocks[i]
    return block[1] - (position - block[0]) - 1

answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

seed = lines[0].split(':')[1].strip()
start_loc = int(lines[1].split(':')[1]) + 100000000000000
pw_length = int(lines[2].split(':')[1])
start_seed = seed 


# There's a better way to do this, but fixing it is a TODO
round = 1
blocks = []
location = len(seed)
while location < start_loc + pw_length + 1:
    start = round - 1
    end = start + round
    blocks.append((location, end))
    location += round 
    round += 1
blocks.append((location, None))  # Make sure we don't fall off the end 
  
answer = ""  
for i in range(pw_length):
    pos = start_loc + i - 1 
    while pos >= len(seed):
        pos = get_position(pos, blocks)
    answer += seed[pos]
    
print("Part 2:", answer )