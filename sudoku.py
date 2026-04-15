# Sudoku CSP Solver using Backtracking + Forward Checking + AC-3

import copy

# Count statistics
backtrack_calls = 0
failures = 0

# Read Sudoku from file
def read_board(filename):
    board = []
    with open(filename, 'r') as f:
        for line in f:
            board.append([int(x) for x in line.strip()])
    return board

# Get neighbors of a cell
def get_neighbors(row, col):
    neighbors = set()

    # Row and Column
    for i in range(9):
        neighbors.add((row, i))
        neighbors.add((i, col))

    # 3x3 grid
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(3):
        for j in range(3):
            neighbors.add((start_row + i, start_col + j))

    neighbors.remove((row, col))
    return neighbors

# Initialize domains
def init_domains(board):
    domains = {}
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                domains[(i, j)] = set(range(1, 10))
            else:
                domains[(i, j)] = {board[i][j]}
    return domains

# AC-3 Algorithm
def ac3(domains):
    queue = [(xi, xj) for xi in domains for xj in get_neighbors(*xi)]

    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            for xk in get_neighbors(*xi):
                if xk != xj:
                    queue.append((xk, xi))
    return True

def revise(domains, xi, xj):
    revised = False
    for x in set(domains[xi]):
        if all(x == y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True
    return revised

# Check consistency
def is_valid(domains, var, value):
    for neighbor in get_neighbors(*var):
        if len(domains[neighbor]) == 1 and value in domains[neighbor]:
            return False
    return True

# Forward checking
def forward_check(domains, var, value):
    new_domains = copy.deepcopy(domains)
    new_domains[var] = {value}

    for neighbor in get_neighbors(*var):
        if value in new_domains[neighbor]:
            new_domains[neighbor].remove(value)
            if len(new_domains[neighbor]) == 0:
                return None
    return new_domains

# Select unassigned variable
def select_unassigned(domains):
    for var in domains:
        if len(domains[var]) > 1:
            return var
    return None

# Backtracking
def backtrack(domains):
    global backtrack_calls, failures
    backtrack_calls += 1

    var = select_unassigned(domains)
    if var is None:
        return domains

    for value in domains[var]:
        if is_valid(domains, var, value):
            new_domains = forward_check(domains, var, value)
            if new_domains:
                result = backtrack(new_domains)
                if result:
                    return result

    failures += 1
    return None

# Solve Sudoku
def solve(filename):
    global backtrack_calls, failures
    backtrack_calls = 0
    failures = 0

    board = read_board(filename)
    domains = init_domains(board)

    ac3(domains)
    result = backtrack(domains)

    print("Solution:")
    for i in range(9):
        row = []
        for j in range(9):
            row.append(list(result[(i, j)])[0])
        print(row)

    print("Backtrack Calls:", backtrack_calls)
    print("Failures:", failures)

# Example
solve("board1.txt")
solve("board2.txt")
solve("board3.txt")
solve("board5.txt")