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
    lines = [list(l.strip()) for l in infile]
height = len(lines)
width = len(lines[0])

def has_up_connection(row, col, board):
    row = row - 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return False 
    return board[row][col] in ['|', '7', 'F']

def no_up_connection(row, col, board):
    row = row - 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return True 
    return board[row][col] not in ['|', '7', 'F', '.']

def has_down_connection(row, col, board):
    row = row + 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return False 
    return board[row][col] in ['|', 'J', 'L']

def no_down_connection(row, col, board):
    row = row + 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return True 
    return board[row][col] not in ['|', 'J', 'L', '.']

def has_left_connection(row, col, board):
    col = col - 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return False 
    return board[row][col] in ['-', 'F', 'L']

def no_left_connection(row, col, board):
    col = col - 1
    if row < 0 or row >= height or col < 0 or col >= width:
        return True 
    return board[row][col] not in ['-', 'F', 'L', '.']

def has_right_connection(row, col, board):
    col = col + 1 
    if row < 0 or row >= height or col < 0 or col >= width:
        return False 
    return board[row][col] in ['-', 'J', '7']

def no_right_connection(row, col, board):
    col = col + 1 
    if row < 0 or row >= height or col < 0 or col >= width:
        return True 
    return board[row][col] not in ['-', 'J', '7', '.']

def process_location(row, col, board):
    if board[row][col] != '.':
        return # We only want to replace .'s 
    if (has_up_connection(row, col, board) and has_down_connection(row, col, board)) or \
        (no_right_connection(row, col, board) and no_left_connection(row, col, board)):
            board[row][col] = '|'
    if (no_up_connection(row, col, board) and no_down_connection(row, col, board)) or \
        (has_right_connection(row, col, board) and has_left_connection(row, col, board)):
            board[row][col] = '-'         
    if (no_right_connection(row, col, board) and no_down_connection(row, col, board)) or \
        (has_up_connection(row, col, board) and has_left_connection(row, col, board)):
            board[row][col] = 'J'   
    if (has_up_connection(row, col, board) and has_right_connection(row, col, board)) or \
        (no_down_connection(row, col, board) and no_left_connection(row, col, board)):
            board[row][col] = 'L'   
    if (has_left_connection(row, col, board) and has_down_connection(row, col, board)) or \
        (no_right_connection(row, col, board) and no_up_connection(row, col, board)):
            board[row][col] = '7'  
    if (has_right_connection(row, col, board) and has_down_connection(row, col, board)) or \
        (no_up_connection(row, col, board) and no_left_connection(row, col, board)):
            board[row][col] = 'F'  

def process_board(board):
    for r in range(height):
        for c in range(width):
            process_location(r, c, board)
            
def get_board_str(board):
    return "\n".join("".join(l) for l in board)   

def score_board(board):
    values = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    total = 0
    for r in range(height):
        for c in range(width):
            factor = 1000 * c + r + 1
            total += factor * values.get(board[r][c], 0)
    return total 


old_board = get_board_str(lines)
new_board = ""

# print(old_board)
while old_board != new_board:
    old_board = new_board
    process_board(lines)
    new_board = get_board_str(lines)
    # print('************')
    # print(new_board)
           
            

print("Part 1:", score_board(lines))
