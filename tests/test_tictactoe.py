"""Offline unit tests verifying Tic-Tac-Toe rules and minimax optimality."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import random
import unittest

import tictactoe as ttt


class TestTicTacToe(unittest.TestCase):
    def test_version_and_initial_state(self):
        self.assertEqual(ttt.__version__, "1.0.0")
        board = ttt.initial_state()
        self.assertEqual(ttt.player(board), ttt.X)
        self.assertEqual(len(ttt.actions(board)), 9)
        self.assertFalse(ttt.terminal(board))
        self.assertIsNone(ttt.winner(board))
        self.assertEqual(ttt.utility(board), 0)

    def test_result_immutability_and_validation(self):
        board = ttt.initial_state()
        next_board = ttt.result(board, (1, 1))
        self.assertIsNone(board[1][1])
        self.assertEqual(next_board[1][1], ttt.X)
        self.assertEqual(ttt.player(next_board), ttt.O)

        with self.assertRaises(ValueError):
            ttt.result(next_board, (1, 1))  # occupied
        with self.assertRaises(ValueError):
            ttt.result(next_board, (3, 0))  # out of bounds
        with self.assertRaises(ValueError):
            ttt.result(next_board, (-1, 0))  # negative index

    def test_winner_rows_cols_diagonals_and_tie(self):
        row_win = [[ttt.X, ttt.X, ttt.X], [ttt.O, ttt.O, None], [None, None, None]]
        self.assertEqual(ttt.winner(row_win), ttt.X)
        self.assertEqual(ttt.utility(row_win), 1)
        self.assertTrue(ttt.terminal(row_win))

        col_win = [[ttt.O, ttt.X, None], [ttt.O, ttt.X, None], [ttt.O, None, ttt.X]]
        self.assertEqual(ttt.winner(col_win), ttt.O)
        self.assertEqual(ttt.utility(col_win), -1)

        diag_win = [[ttt.X, ttt.O, None], [None, ttt.X, ttt.O], [None, None, ttt.X]]
        self.assertEqual(ttt.winner(diag_win), ttt.X)

        tie = [[ttt.X, ttt.O, ttt.X], [ttt.X, ttt.O, ttt.O], [ttt.O, ttt.X, ttt.X]]
        self.assertIsNone(ttt.winner(tie))
        self.assertTrue(ttt.terminal(tie))
        self.assertEqual(ttt.utility(tie), 0)

    def test_minimax_ai_vs_ai_always_ties(self):
        board = ttt.initial_state()
        while not ttt.terminal(board):
            move = ttt.minimax(board)
            self.assertIsNotNone(move)
            board = ttt.result(board, move)
        self.assertIsNone(ttt.winner(board))

    def test_minimax_never_loses_against_random_opponent(self):
        rng = random.Random(42)
        for ai_mark in (ttt.X, ttt.O):
            for _ in range(25):
                board = ttt.initial_state()
                while not ttt.terminal(board):
                    if ttt.player(board) == ai_mark:
                        move = ttt.minimax(board)
                    else:
                        move = rng.choice(sorted(ttt.actions(board)))
                    board = ttt.result(board, move)
                self.assertIn(ttt.winner(board), (ai_mark, None))

    def test_minimax_takes_immediate_win_and_blocks(self):
        win_now = [[ttt.X, ttt.X, None], [ttt.O, ttt.O, None], [None, None, None]]
        self.assertEqual(ttt.minimax(win_now), (0, 2))

        block_now = [[ttt.X, ttt.X, None], [ttt.O, None, None], [None, None, None]]
        self.assertEqual(ttt.minimax(block_now), (0, 2))

        self.assertIsNone(ttt.minimax([[ttt.X, ttt.X, ttt.X], [ttt.O, ttt.O, None], [None, None, None]]))

    def test_difficulty_and_score_actions(self):
        rng = random.Random(7)
        board = ttt.initial_state()
        self.assertIn(ttt.choose_move(board, "easy", rng=rng), ttt.actions(board))
        self.assertIn(ttt.choose_move(board, "medium", rng=rng), ttt.actions(board))
        self.assertIn(ttt.choose_move(board, "hard", rng=rng), ttt.actions(board))
        with self.assertRaises(ValueError):
            ttt.choose_move(board, "impossible")

        endgame = [[ttt.X, ttt.X, None], [ttt.O, ttt.O, None], [None, None, None]]
        scores = ttt.score_actions(endgame)
        self.assertEqual(scores[(0, 2)], 1)

    def test_format_board(self):
        rendered = ttt.format_board(ttt.initial_state())
        self.assertEqual(rendered.count("."), 9)

    @unittest.skipUnless(importlib.util.find_spec("streamlit") is not None, "streamlit not installed")
    def test_streamlit_app_smoke(self):
        from streamlit.testing.v1 import AppTest

        app_path = Path(__file__).resolve().parent.parent / "app.py"
        at = AppTest.from_file(str(app_path)).run(timeout=15)
        self.assertFalse(at.exception)


if __name__ == "__main__":
    unittest.main()
