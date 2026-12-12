#!/usr/bin/env python3
import sys
# from collections import Counter, defaultdict, deque, namedtuple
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

# directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]


answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

def reverse_line(values: set, parts: list) -> set:
    if parts[4] == 'acc': # foo - acc
        inverted_values = [int(parts[2]) - value for value in values]
    else:
        assert(parts[2] == 'acc') # acc + foo 
        inverted_values = [value - int(parts[4]) for value in values]
    # See if we need to split
    if 'if' not in parts:
        return set(inverted_values)
    
    # Handle result 
    result = set()
    conditional_value = int(parts[-1])
    if parts[-2] == '<':
        result = set(iv for iv in inverted_values if iv < conditional_value)
        return result.union(val for val in values if val >= conditional_value)
    else:
        assert parts[-2] == '>'
        result = set(iv for iv in inverted_values if iv > conditional_value)
        return result.union(val for val in values if val <= conditional_value)       

acc = {2026}
for i, l in enumerate(reversed(lines)):
    parts = l.split()
    acc = reverse_line(acc, parts) 
    print(i+1,len(acc))


print("Part 2:", len(acc))
