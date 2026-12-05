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
import re

# Itertools Functions:
# product('ABCD', repeat=2)                   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD
# permutations('ABCD', 2)                     AB AC AD BA BC BD CA CB CD DA DB DC
# combinations('ABCD', 2)                     AB AC AD BC BD CD
# combinations_with_replacement('ABCD', 2)    AA AB AC AD BB BC BD CC CD DD

# directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

replace_re = re.compile(r'(\d+)->(\d+)')
button_re = re.compile(r'\[([^\]]+)\]')

def apply_button(button: str, input: int) -> int:
    if button.startswith("+"):
        return input + int(button[1:])
    if button.startswith("*"):
        return input * int(button[1:])
    if button.startswith("/"):
        return input // int(button[1:])
    if "->" in button:
        m = replace_re.match(button)
        s_val = str(input)
        return int(s_val.replace(m[1], m[2]))
    if button == 'bksp':
        return input // 10 
    if button == 'oct':
        return int(f"{input:o}")
    # Just a number
    return 10 * input + int(button)

def safe_apply_button(button: str, input: int) -> int:
    result = apply_button(button, input)
    if result >= 10000:
        return input
    return result 

def apply_all_buttons(input: int, button_list: list) -> set[int]:
    result = set()
    for b in button_list:
        result.add(safe_apply_button(b, input))
    return result 

def button_pass(inputs: set[int], button_list: list[str]) -> set[int]:
    result = set()
    for i in inputs:
        result = result | apply_all_buttons(i, button_list)
    return result  

answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [l.strip() for l in infile]
height = len(lines)
width = len(lines[0])

buttons = button_re.findall(lines[0])

old_values = {}
values = {0}
while old_values !=values: 
    old_values = values 
    values = button_pass(values, buttons)
    
answer = sum(values)

print("Part 2:", answer)
