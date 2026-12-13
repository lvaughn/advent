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
from intervaltree import IntervalTree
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

instructions = []
for l in lines:
    parts = l.split()
    if parts[4] == 'acc':
        op = ['minus', int(parts[2])]
    else:
        op = ['plus', int(parts[4])]
    
    if 'if' in parts:
        op.append(True)
        op.append(parts[-2])
        op.append(int(parts[-1]))
    else:
        op.append(False)
    instructions.append(op)

def process_op(op: list, intervals: IntervalTree) -> IntervalTree:
    result = IntervalTree()
    for interval in list(intervals):
        a = interval.begin
        b = interval.end
        if op[0] == 'plus':
            inv_a = a - op[1]
            inv_b = b - op[1]
        else:
            # Swapping here makes sure the smaller in is in inv_a
            inv_a = op[1] - b + 1
            inv_b = op[1] - a + 1
            
        # print(f"   a,b={a},{b}   inv_a,inv_b={inv_a},{inv_b}")
        if op[2]: # We have a conditional 
            if op[3] == '<':
                if inv_a < op[4]:
                    result.addi(inv_a, min(inv_b, op[4]))
                if b >= op[4]:
                    result.addi(max(a, op[4]), b)
            else: # > 
                if inv_b > op[4] + 1:
                    result.addi(max(inv_a, op[4]+1), inv_b) 
                if a <= op[4]:
                    result.addi(a, min(op[4]+1, b))
        else: # No conditional, always apply
            result.addi(inv_a, inv_b)
    
    result.merge_overlaps(strict=False)
    return result 


intervals = IntervalTree()
intervals.addi(2026, 2027) # Half open

for op in reversed(instructions):
    intervals = process_op(op, intervals)

answer = sum(i[1] - i[0] for i in list(intervals))

print("Part 2:", answer)
