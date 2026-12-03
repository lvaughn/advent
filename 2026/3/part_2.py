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


answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

def valid_point(r, c):
    # print("  valid point", r, c)
    if r < 0 or r >= height:
        return False
    if c < 0 or c >= width:
        return False
    return lines[r][c] == '#'

def is_square(r, c, row_size, col_size):
    # print("is_square", r, c, row_size, col_size)
    if not valid_point(r, c):
        return False 
    r = r + row_size
    c = c + col_size
    if not valid_point(r, c):
        return False        
    # Go down col_size and back row_size
    r = r + col_size
    c = c - row_size 
    if not valid_point(r, c):
        return False 
    # Go back row_wize and up col_size
    r = r - row_size
    c = c - col_size 
    if not valid_point(r, c):
        return False 
    return True 

n_squares = 0

for row in range(height - 1):
    for col in range(width - 1):
        for row_size in range(height - row):
            for col_size in range(1, width - col):
                if is_square(row, col, row_size, col_size):
                    n_squares += 1

print("Part 2:", n_squares)
