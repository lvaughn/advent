#!/usr/bin/env python3
import sys
from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
# from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from frozendict import frozendict
from z3 import Solver, BitVec, Distinct, Int, Real, Sum, sat, Optimize #pip install z3-solver
# from networkx import networkx as nx  
# import sympy as sym
# from intervaltree import IntervalTree
# from shapely import Polygon  # pip install shapely

# import pprint
# from functools import cache
# import numpy as np
import re

# Itertools Functions:
# product('ABCD', repeat=2)                   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD
# permutations('ABCD', 2)                     AB AC AD BA BC BD CA CB CD DA DB DC
# combinations('ABCD', 2)                     AB AC AD BC BD CD
# combinations_with_replacement('ABCD', 2)    AA AB AC AD BB BC BD CC CD DD

# directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

#A is at 10606,13707
at_re = re.compile(r'(\S+) is at (\d+),(\d+)')

# B is +17,-161 from A
from_re = re.compile(r'(\S+) is ([+-]\d+),([+-]\d+) from (\S+)')

# D is between E and B
between_re = re.compile(r'(\S+) is between (\S+) and (\S+)')

answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

s = Solver()

for l in lines:
    m = at_re.match(l)
    if m is not None:
        x = Int(f"{m[1]}x")
        y = Int(f"{m[1]}y")
        s.add(x == int(m[2]))
        s.add(y == int(m[3]))
    else:
        m = from_re.match(l)
        if m is not None:
            start_x = Int(f"{m[4]}x")
            start_y = Int(f"{m[4]}y")
            end_x = Int(f"{m[1]}x")
            end_y = Int(f"{m[1]}y")
            s.add(end_x == start_x + int(m[2]))
            s.add(end_y == start_y + int(m[3]))
        else:
            m = between_re.match(l)
            assert m is not None 
            mid_x = Int(f"{m[1]}x")
            mid_y = Int(f"{m[1]}y")
            a_x = Int(f"{m[2]}x")
            a_y = Int(f"{m[2]}y")
            b_x = Int(f"{m[3]}x")
            b_y = Int(f"{m[3]}y")   
            s.add(mid_x == a_x/2 + b_x/2)
            s.add(mid_y == (a_y + b_y)/2)

            

if s.check() == sat:
    m = s.model()

    x = Int("SHOVELx")
    y = Int("SHOVELy")
    print(f"Part 1: {m[x]},{m[y]}")
    
    x = Int("Xx")
    y = Int("Xy")
    print(f"Part 2: {m[x]},{m[y]}")
else:
    print("Sat failed")
