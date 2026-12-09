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

def find_point(label: str, directions: dict) -> tuple:
    d = directions[label]
    if d[0] == 'at':
        return (d[1], d[2])
    elif d[0] == 'from':
        other_pt = find_point(d[1], directions)
        return (other_pt[0] + d[2], other_pt[1] + d[3])
    elif d[0] == 'between':
        pt_a = find_point(d[1], directions)
        pt_b = find_point(d[2], directions)
        return int((pt_a[0]+pt_b[0])/2), int((pt_a[1]+pt_b[1])/2)


answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

directions = defaultdict(list)
for l in lines:
    m = at_re.match(l)
    if m is not None:
        directions[m[1]] = ('at', int(m[2]), int(m[3]))
    else:
        m = from_re.match(l)
        if m is not None:
            directions[m[1]] = ('from', m[4], int(m[2]), int(m[3]))
        else:
            m = between_re.match(l)
            directions[m[1]] = ('between', m[2], m[3])
            



print("Part 1:", find_point('SHOVEL', directions))

