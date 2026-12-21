"""Tic Tac Toe game engine with alpha-beta pruned minimax AI."""

from __future__ import annotations

import math
import random
from typing import Dict, List, Optional, Set, Tuple

__version__ = "1.0.0"

X = "X"
O = "O"
EMPTY = None

Board = List[List[Optional[str]]]
Action = Tuple[int, int]
DIFFICULTIES = ("easy", "medium", "hard")


def initial_state() -> Board:
    """Return the empty 3x3 starting board."""
    return [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]


def player(board: Board) -> str:
    """Return the player ('X' or 'O') who has the next turn."""
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    return X if x_count == o_count else O


def actions(board: Board) -> Set[Action]:
    """Return the set of all empty (row, col) positions."""
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] is EMPTY}


def result(board: Board, action: Action) -> Board:
    """Return a new board after applying `action` without mutating `board`."""
    if len(action) != 2:
        raise ValueError(f"Action must be a (row, col) pair, got {action!r}.")
    i, j = action
    if not (0 <= i < 3 and 0 <= j < 3):
        raise ValueError(f"Action {action} is out of bounds for a 3x3 board.")
    if board[i][j] is not EMPTY:
        raise ValueError(f"Cell {action} is already occupied by {board[i][j]}.")

    new_board = [row.copy() for row in board]
    new_board[i][j] = player(board)
    return new_board


def winner(board: Board) -> Optional[str]:
    """Return 'X' or 'O' if that player has won, otherwise None."""
    for mark in (X, O):
        for i in range(3):
            if all(board[i][j] == mark for j in range(3)) or all(
                board[j][i] == mark for j in range(3)
            ):
                return mark
        if all(board[i][i] == mark for i in range(3)) or all(
            board[i][2 - i] == mark for i in range(3)
        ):
            return mark
    return None


def terminal(board: Board) -> bool:
    """Return True if the game is over (win or tie), False otherwise."""
    return winner(board) is not None or all(
        all(cell is not None for cell in row) for row in board
    )


def utility(board: Board) -> int:
    """Return 1 if X won, -1 if O won, and 0 for a tie or non-terminal board."""
    win = winner(board)
    return 1 if win == X else -1 if win == O else 0


def _alpha_beta(board: Board, alpha: float, beta: float) -> float:
    if terminal(board):
        return float(utility(board))

    current = player(board)
    if current == X:
        value = -math.inf
        for action in sorted(actions(board)):
            value = max(value, _alpha_beta(result(board, action), alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value

    value = math.inf
    for action in sorted(actions(board)):
        value = min(value, _alpha_beta(result(board, action), alpha, beta))
        beta = min(beta, value)
        if beta <= alpha:
            break
    return value


def score_actions(board: Board) -> Dict[Action, int]:
    """Return minimax utility score (+1 X win, 0 tie, -1 O win) for each legal move."""
    if terminal(board):
        return {}
    return {
        action: int(_alpha_beta(result(board, action), -math.inf, math.inf))
        for action in sorted(actions(board))
    }


def minimax(board: Board) -> Optional[Action]:
    """Return the optimal (row, col) action using alpha-beta pruned minimax."""
    if terminal(board):
        return None

    scores = score_actions(board)
    if player(board) == X:
        return max(scores, key=lambda act: scores[act])
    return min(scores, key=lambda act: scores[act])


def choose_move(
    board: Board,
    difficulty: str = "hard",
    rng: Optional[random.Random] = None,
) -> Optional[Action]:
    """Select an AI move according to difficulty ('easy', 'medium', 'hard')."""
    if terminal(board):
        return None

    diff = difficulty.strip().lower()
    if diff not in DIFFICULTIES:
        raise ValueError(f"Unsupported difficulty '{difficulty}'. Choose from {DIFFICULTIES}.")

    chooser = rng or random
    legal = sorted(actions(board))

    if diff == "easy":
        return chooser.choice(legal)
    if diff == "medium" and chooser.random() < 0.4:
        return chooser.choice(legal)
    return minimax(board)


def format_board(board: Board) -> str:
    """Render the board as a readable ASCII grid."""
    rows = []
    for r in range(3):
        cells = [board[r][c] if board[r][c] is not None else "." for c in range(3)]
        rows.append(" | ".join(cells))
    return "\n---------\n".join(rows)
