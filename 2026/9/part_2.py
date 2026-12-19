#!/usr/bin/env python3
import sys
# from collections import Counter, defaultdict, deque, namedtuple
# from string import ascii_uppercase, ascii_lowercase, digits
# from itertools import count, product, permutations, combinations, combinations_with_replacement
# from sortedcontainers import SortedSet, SortedDict, SortedList
# from z3 import Solver, BitVec, Distinct, Int, Sum, sat, Optimize #pip install z3-solver
# from frozendict import frozendict 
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

directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]


answer = 0
with open(sys.argv[1], 'r') as infile:
    lines = [list(l.strip()) for l in infile]
height = len(lines)
width = len(lines[0])

class ImpossiblePosition(Exception):
    pass 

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
    has_up = has_up_connection(row, col, board)
    has_down = has_down_connection(row, col, board)
    has_left= has_left_connection(row, col, board)
    has_right = has_right_connection(row, col, board)
    
    no_up = no_up_connection(row, col, board)
    no_down = no_down_connection(row, col, board)
    no_left = no_left_connection(row, col, board)
    no_right = no_right_connection(row, col, board)
    

    if sum([has_up, has_down, has_left, has_right]) > 2:
        # This can't happen
        raise ImpossiblePosition
    
    if sum([no_up, no_down, no_left, no_right]) > 2:
        # This can't happen
        raise ImpossiblePosition
    
    if (has_up and has_down) or \
        (no_right and no_left):
            board[row][col] = '|'
            return 
    if (no_up and no_down) or \
        (has_right and has_left):
            board[row][col] = '-'         
            return
    if (no_right and no_down) or \
        (has_up and has_left):
            board[row][col] = 'J'   
            return 
    if (has_up and has_right) or \
        (no_down and no_left):
            board[row][col] = 'L'   
            return
    if (has_left and has_down) or \
        (no_right and no_up):
            board[row][col] = '7'  
            return 
    if (has_right and has_down) or \
        (no_up and no_left):
            board[row][col] = 'F'  
            
def expand_board(start_board):
    # Copy the board and expand required traces
    board = [list(l) for l in get_board_str(start_board).split("\n")]
    old_board_str = get_board_str(board)
    new_board_str = ""
    while old_board_str != new_board_str:
        old_board_str = new_board_str
        process_board(board)
        new_board_str = get_board_str(board)
    return board 

def count_pipes(board):
    board_str = get_board_str(board)
    return len([ch for ch in board_str if ch in ['|', '-', '7', 'F', 'J', 'L']])

def get_possible_pipes(row, col, board):
    assert board[row][col] == '.'
    result = ['|', '-', '7', 'F', 'J', 'L']
    if no_up_connection(row, col, board):
        result = [p for p in result if p not in ['|', 'J', 'L']]
    if no_down_connection(row, col, board):
        result = [p for p in result if p not in ['|', '7', 'f']]
    if no_right_connection(row, col, board):
        result = [p for p in result if p not in ['-', 'F', 'L']]
    if no_left_connection(row, col, board):
        result = [p for p in result if p not in ['-', '7', 'J']]
    if has_right_connection(row, col, board):
        result = [p for p in result if p not in ['|', 'J', '7']]
    if has_left_connection(row, col, board):
        result = [p for p in result if p not in ['|', 'F', 'L']]
    if has_up_connection(row, col, board):
        result = [p for p in result if p not in ['-', 'F', '7']]     
    if has_down_connection(row, col, board):
        result = [p for p in result if p not in ['-', 'J', 'L']]
    # print(f"possible_pipes:{row},{col}:{result}")
    return result 

def find_next_cell(board):
    for r in range(height):
        for c in range(width):
            if board[r][c] == '.':
                if len(get_possible_pipes(r, c, board)) == 2:
                    return (r, c)
    return None, None 

def print_board(board):
    for row in board:
        print("".join(row))

def find_solution(board, depth):
    # indent = " " * (depth * 2)
    r, c = find_next_cell(board)
    # print(f"{indent}Find Solution ({r},{c})")
    # print(get_board_str(board, depth*2))
    # print(f"{indent}loop_len={loop_len}, count_pipes={count_pipes(board)}")
    if r is None:
        loop_len = loop_length(board, [(0, 0)])
        if loop_len == expected_pipes:
            print("Part 2:", score_board(board)) # We're done
            sys.exit(0) 
        return # Not a solution, give up
    for pipe in get_possible_pipes(r, c, board):
        # print(f"  Checking {r},{c} {pipe}")
        board[r][c] = pipe 
        try: 
            new_board = expand_board(board)
            changed_cells = get_changed_cells(new_board, board)
            changed_cells.append((r, c))
            loop_len = loop_length(new_board, changed_cells)
            if 0 < loop_len < expected_pipes:
                # If this leads to a smaller loop, no need to keep going            
                # print("LGV ** Found small loop", loop_len, expected_pipes, count_pipes(board), r, c)
                continue 
            find_solution(new_board, depth + 1)
        except ImpossiblePosition: 
            # This lead to an impossible position
            # print("Found bad position")
            pass
        board[r][c] = '.'
    
def get_changed_cells(old_board, new_board):
    cells = []
    for r in range(height):
        for c in range(width):
            if old_board[r][c] != new_board[r][c]:
                cells.append((r, c))
    return cells 
  
def loop_length(board, changed_cells):
    # print_board(board)
    visited = set()
    for cell in changed_cells:
        if cell in visited:
            continue 
        path_length, tested = loop_length_helper(board, cell[0], cell[1])
        if path_length > 0:
            # print(cell, path_length)
            return path_length
        visited = visited | tested 
    return -1 
        
def loop_length_helper(board, r, c):
    visited = set() 
    direction = 2
    if board[r][c] not in ['-', 'L', 'F']: # we can't go to the right
        direction = 1 # Go down, which works for |, and 7
        if board[r][c] == 'J': 
            direction = 3 # Must go left
        
    while (r, c) not in visited: 
        visited.add((r, c))
        # Move
        r += directions[direction][0]
        c += directions[direction][1]
        
        if r < 0 or r >= height or c < 0 or c >= width:
            print_board(board)
            # print("OFF EDGE", r, c, direction)
            assert False # We're off the edge
            
        assert board[r][c] != '#'
        
        # print(f"LGV:{r},{c}={board[r][c]} (dir={direction})")
        if board[r][c] == '.':
            return -1, visited # Not a pipe 
        
        # See our next direction   = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        piece = board[r][c]
        match direction: 
            case 0: # Headed up
                if piece == '7':
                    direction = 3
                elif piece == 'F':
                    direction = 2
            case 1: # Headed down 
                if piece == 'L': 
                    direction = 2
                elif piece == 'J':
                    direction = 3
            case 2: # Headed right 
                if piece == 'J': 
                    direction = 0
                elif piece == '7':
                    direction = 1
            case 3: # Headed left 
                if piece == 'L': 
                    direction = 0
                elif piece == 'F':
                    direction = 1
            case _:
                assert False 
    # print(visited)
    return len(visited), visited

def process_board(board):
    for r in range(height):
        for c in range(width):
            process_location(r, c, board)
            
def get_board_str(board, indent=0):
    prefix = " " * indent
    return f"\n".join(prefix + a for a in ["".join(l) for l in board])   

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


expected_pipes = sum(len([ch for ch in l if ch != '#']) for l in lines)
expanded = expand_board(lines)
# print(get_board_str(expanded))
find_solution(expanded, 0)           
            

# print("Part 2:", score_board(expanded))
