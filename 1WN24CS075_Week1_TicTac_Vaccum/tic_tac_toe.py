# Week 1 (a): Tic-Tac-Toe game - Human (X) vs Computer (O)
#
# The computer does not use any standard search algorithm (no minimax).
# It picks its move with simple rules, checked in this order:
#   1. If it can complete a line of three, it plays there and wins.
#   2. If the human can complete a line on the next move, it blocks it.
#   3. Otherwise it takes the centre, then a corner, then a side.

USN = "1WN24CS075"

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


def show(board):
    for r in range(3):
        print("   " + " | ".join(board[3 * r:3 * r + 3]))


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def completing_move(board, mark):
    """Return the empty cell that would give `mark` three in a line, else None."""
    for line in WIN_LINES:
        values = [board[i] for i in line]
        if values.count(mark) == 2 and values.count(" ") == 1:
            return line[values.index(" ")]
    return None


def computer_move(board, me, opponent):
    for mark in (me, opponent):          # rule 1: win, rule 2: block
        cell = completing_move(board, mark)
        if cell is not None:
            return cell
    for group in ([4], [0, 2, 6, 8], [1, 3, 5, 7]):   # rule 3: centre, corner, side
        for cell in group:
            if board[cell] == " ":
                return cell


def human_move(board):
    while True:
        text = input("Enter your move (1-9): ").strip()
        if text.isdigit() and 1 <= int(text) <= 9 and board[int(text) - 1] == " ":
            return int(text) - 1
        print("Invalid move, try again.")


def main():
    print(f"USN: {USN}")
    print("Tic-Tac-Toe: you are X, the computer is O.")
    print("Cells are numbered:")
    show([str(i) for i in range(1, 10)])

    board = [" "] * 9
    turn = "X"
    while True:
        if turn == "X":
            cell = human_move(board)
        else:
            cell = computer_move(board, "O", "X")
            print(f"Computer plays {cell + 1}")
        board[cell] = turn
        show(board)

        w = winner(board)
        if w:
            print("You win!" if w == "X" else "Computer wins!")
            break
        if " " not in board:
            print("It's a draw!")
            break
        turn = "O" if turn == "X" else "X"


if __name__ == "__main__":
    main()
