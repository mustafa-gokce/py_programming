"""
Test that each row of a new board is a list of its own.
"""

import unittest

import board


class TestBoard(unittest.TestCase):
    def test_new_board_has_only_empty_fields(self) -> None:
        empty_row = [board.EMPTY] * board.SIZE
        self.assertEqual(board.create_board(), [empty_row, empty_row, empty_row])

    def test_move_changes_only_one_row(self) -> None:
        # create a board, each row must be a list of its own
        new_board = board.create_board()
        self.assertEqual(len(new_board), board.SIZE)

        # change one field, the other rows must stay empty
        new_board[0][2] = board.CROSS
        changed_row = [board.EMPTY, board.EMPTY, board.CROSS]
        empty_row = [board.EMPTY] * board.SIZE
        self.assertEqual(new_board, [changed_row, empty_row, empty_row])
