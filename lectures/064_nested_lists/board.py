"""
Show a tic-tac-toe board after three moves.
"""

SIZE = 3  # rows, and fields in each row
EMPTY = "."  # mark of a field without a move
CROSS = "X"  # mark of the first player
NOUGHT = "O"  # mark of the second player


def create_board() -> list[list[str]]:
    """
    Create an empty board: a list of rows, and each row is a list of fields.
    """
    board: list[list[str]] = []

    # create a new list for each row, no two rows may share one
    for _ in range(SIZE):
        board.append([EMPTY] * SIZE)

    # expose the board
    return board


def print_board(board: list[list[str]]) -> None:
    """
    Print one line for each row of the board.
    """
    for row in board:
        for field in row:
            print(field, end=" ")

        # end the line, once after the fields of each row
        print()


def main() -> None:
    """
    Show a board after three moves, and the field in the middle.
    """
    board = create_board()

    # play three moves, row first, both indexes count from zero
    board[1][1] = CROSS
    board[0][0] = NOUGHT
    board[0][2] = CROSS

    # show the whole board, then one field with its two indexes
    print_board(board)
    print(f"Middle: {board[1][1]}")


if __name__ == "__main__":
    main()
