"""Zero-dependency terminal CLI for AI Tic-Tac-Toe."""

from __future__ import annotations

import argparse

import tictactoe as ttt


def play_cli(human_player: str = ttt.X, difficulty: str = "hard") -> None:
    board = ttt.initial_state()
    print(f"\nAI Tic-Tac-Toe — You are {human_player} | AI difficulty: {difficulty}\n")

    while not ttt.terminal(board):
        print(ttt.format_board(board))
        print()
        if ttt.player(board) == human_player:
            raw = input("Enter your move as 'row col' (0-2, e.g. 1 1): ").strip()
            try:
                r, c = map(int, raw.split())
                board = ttt.result(board, (r, c))
            except ValueError as exc:
                print(f"Invalid move: {exc}\n")
        else:
            move = ttt.choose_move(board, difficulty=difficulty)
            print(f"AI plays: {move}\n")
            if move is not None:
                board = ttt.result(board, move)

    print(ttt.format_board(board))
    win = ttt.winner(board)
    print("\nGame Over:", "Tie!" if win is None else f"{win} wins!")


def main() -> None:
    parser = argparse.ArgumentParser(description="Play Tic-Tac-Toe against an alpha-beta minimax AI.")
    parser.add_argument("--player", choices=[ttt.X, ttt.O], default=ttt.X, help="Choose X or O.")
    parser.add_argument(
        "--difficulty", choices=list(ttt.DIFFICULTIES), default="hard", help="AI difficulty."
    )
    args = parser.parse_args()
    play_cli(human_player=args.player, difficulty=args.difficulty)


if __name__ == "__main__":
    main()
