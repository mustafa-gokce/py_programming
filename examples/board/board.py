"""
Show a tic-tac-toe board after three moves.
"""

SIZE = 3


def create_board() -> list[list[str]]:
    """
    Get an empty board: a list of rows, and each row is a list of fields.
    """
    board: list[list[str]] = []

    # each iteration creates a new list, so no two rows are the same list
    for _ in range(SIZE):
        board.append(["."] * SIZE)
    return board


def print_board(board: list[list[str]]) -> None:
    """
    Print one line for each row of the board.
    """
    for row in board:
        for field in row:
            print(field, end=" ")

        # this ends the line, once after the fields of each row
        print()


def main() -> None:
    """
    Make three moves, print the board and the field in the middle.
    """
    board = create_board()

    # the first index picks the row, the second one the field in that row, both count from zero
    board[1][1] = "X"
    board[0][0] = "O"
    board[0][2] = "X"

    # show the whole board, then read one field with two indexes
    print_board(board)
    print(f"Middle: {board[1][1]}")


if __name__ == "__main__":
    main()
