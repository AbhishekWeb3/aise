
import random

def calculate_conflicts(board):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):

            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def hill_climbing():

    board = [1,4,7,5,2,6,1,4]

    while True:

        current = calculate_conflicts(board)

        if current == 0:
            return board

        best_board = board
        best = current

        for col in range(8):
            for row in range(8):

                new_board = board.copy()
                new_board[col] = row

                conflicts = calculate_conflicts(new_board)

                if conflicts < best:
                    best = conflicts
                    best_board = new_board

        if best == current:
            return None

        board = best_board


solution = hill_climbing()

if solution:
    print("Solution found:", solution)

    for row in range(8):
        for col in range(8):
            if solution[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

else:
    print("No solution found.")
# ALGORITHM:
# 1. Generate a random board containing 8 queens.
# 2. Calculate row and diagonal conflicts.
# 3. If conflicts are zero, return the solution.
# 4. Initialize the current board as the best board.
# 5. Generate neighbours by moving one queen at a time.
# 6. Calculate conflicts for each neighbouring board.
# 7. Update the best board if fewer conflicts are found.
# 8. If no improvement is possible, return failure.
# 9. Replace the current board with the best board.
# 10. Repeat until a solution is found or search gets stuck.
# 11. Display the final chessboard if a solution is found.