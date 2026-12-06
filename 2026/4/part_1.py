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

def will_work(orig_pattern: str, orig_target: str) -> str:
    target = orig_target
    pattern = orig_pattern
    while len(target) > 0:
        start_pattern = pattern
        if len(pattern) < len(target):
            pattern = pattern[:len(target)]
        new_pattern = ""
        for p, t in zip(pattern, target):
            if p == t:
                new_pattern += p 
            else:
                if p == '?':
                    new_pattern += t 
                elif t == '?':
                    new_pattern += p 
                else:
                    # Not equal and the pattern isn't a wildcard
                    return None 
        pattern = new_pattern
        target = target[len(pattern):]
    return start_pattern 
    
for target in lines:
    pattern = "?"
    result = will_work(pattern, target)
    while result is None:
        pattern += "?"         
        result = will_work(pattern, target)
    answer += len(pattern)
    
print("Part 1:", answer)

big_target = "".join(lines)
pattern = "?"
result = will_work(pattern, big_target)
while result is None:
    pattern += "?"
    result = will_work(pattern, big_target)
print("Part 2:", len(result))