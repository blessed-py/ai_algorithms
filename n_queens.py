# N-Queen's Problem (Set N = 4 for 4-Queens, or 8 for 8-Queens)
N = 8

# Creating the board
board = [[0 for _ in range(N)] for _ in range(N)]

def print_board(board):
    for row in board:
        for cell in row:
            print(cell, end=" ")
        print()
    print()

def is_safe(board, row, col):
    """Check whether a queen can be placed at board[row][col]"""
    for i in range(row):
        if board[i][col] == 1:
            return False
            
    # Check upper-left Diagonal
    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1
        
    # Check upper-right diagonal
    i = row - 1
    j = col + 1
    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1
        
    return True

def solve_queens(board, row):
    """Solve the N-Queens problem using backtracking"""
    # Base Case: all Queens have been placed
    if row == N:
        return True
        
    # Try every column in the current row
    for col in range(N):
        # Check whether the position is safe
        if is_safe(board, row, col):
            # Place the queen
            board[row][col] = 1
            
            # Recursively place queen in the next row
            if solve_queens(board, row + 1):
                return True
            
            # Backtrack
            board[row][col] = 0
            
    return False

# Solve the problem
if solve_queens(board, 0):
    print(f"One solution for the {N}-Queens Problem is:\n")
    for row in board:
        for cell in row:
            if cell == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
else:
    print("No solution exists.")