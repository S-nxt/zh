# --------------------------------------------------------------
#  Tic-Tac-Toe with Minimax – NO import math
# --------------------------------------------------------------

# ------------------ Initialize Board ------------------
def create_board():
    """Return a 3×3 board as a flat list of 9 spaces."""
    return [" "] * 9

# ------------------ Display Board ------------------
def print_board(board):
    for i in range(3):
        row = f"{board[i*3]} | {board[i*3+1]} | {board[i*3+2]}"
        print(row)
        if i < 2:
            print("--+---+--")
    print()

# ------------------ Check for Winner ------------------
def check_winner(board):
    """Return 'X', 'O', 'Tie' or None."""
    win_positions = (
        (0,1,2), (3,4,5), (6,7,8),   # rows
        (0,3,6), (1,4,7), (2,5,8),   # columns
        (0,4,8), (2,4,6)             # diagonals
    )
    for a, b, c in win_positions:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "Tie"
    return None

# ------------------ Minimax (no math import) ------------------
def minimax(board, is_maximizing):
    """Return the score for the current board."""
    winner = check_winner(board)
    if winner == "O":          # AI
        return 1
    if winner == "X":          # Human
        return -1
    if winner == "Tie":
        return 0

    # Use float('inf') instead of math.inf
    if is_maximizing:          # AI tries to maximise
        best = -float('inf')
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(board, False))
                board[i] = " "
        return best
    else:                      # Human tries to minimise
        best = float('inf')
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(board, True))
                board[i] = " "
        return best

# ------------------ AI Move ------------------
def ai_move(board):
    """Make the best move for 'O'."""
    best_score = -float('inf')
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, best_move = score, i
    board[best_move] = "O"

# ------------------ Main Game Loop ------------------
def main():
    board = create_board()
    print("=== Tic-Tac-Toe ===")
    print("You = X, AI = O   (positions 0-8)")
    print_board(board)

    while True:
        # ---- Human turn ----
        while True:
            try:
                move = int(input("Your move (0-8): "))
                if 0 <= move <= 8 and board[move] == " ":
                    board[move] = "X"
                    break
                print("Invalid move – try again.")
            except ValueError:
                print("Enter a number 0-8.")

        print_board(board)
        if check_winner(board):
            break

        # ---- AI turn ----
        print("AI thinking…")
        ai_move(board)
        print_board(board)
        if check_winner(board):
            break

    # ---- Game over message ----
    result = check_winner(board)
    if result == "Tie":
        print("It's a tie!")
    else:
        print(f"{result} wins!")

# ------------------ Run ------------------
if __name__ == "__main__":
    main()