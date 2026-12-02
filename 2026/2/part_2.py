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

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

counts = Counter(lines[0])
distance = 6 * counts["r"]
distance += 5 # move to v
distance += 6 * (counts["v"] - 1)
distance += 5 # move to b
distance += 6 * (counts["b"] - 1)
distance += 5 # move to g
distance += 6 * (counts["g"] - 1)
distance += 5 # move to y
distance += 6 * (counts["y"] - 1)
distance += 5 # move to o
distance += 6 * (counts["o"] - 1)
print("Part 2", distance)
