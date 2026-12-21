"""Pygame desktop UI for AI Tic-Tac-Toe (headless-safe import)."""

from __future__ import annotations

import sys
import time
from pathlib import Path

import tictactoe as ttt

try:
    import pygame  # type: ignore
except ImportError:  # pragma: no cover - optional dependency
    pygame = None


def main() -> None:
    if pygame is None:
        print("Pygame is not installed. Install with `pip install -e \".[pygame]\"` or run `python3 cli.py`.")
        return

    pygame.init()
    size = width, height = 600, 400
    black = (0, 0, 0)
    white = (255, 255, 255)

    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("AI Tic-Tac-Toe")

    font_path = Path(__file__).resolve().parent / "OpenSans-Regular.ttf"
    if font_path.is_file():
        medium_font = pygame.font.Font(str(font_path), 28)
        large_font = pygame.font.Font(str(font_path), 40)
        move_font = pygame.font.Font(str(font_path), 60)
    else:
        medium_font = pygame.font.SysFont(None, 28)
        large_font = pygame.font.SysFont(None, 40)
        move_font = pygame.font.SysFont(None, 60)

    user = None
    board = ttt.initial_state()
    ai_turn = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        screen.fill(black)

        if user is None:
            title = large_font.render("Play Tic-Tac-Toe", True, white)
            title_rect = title.get_rect(center=(width / 2, 50))
            screen.blit(title, title_rect)

            play_x_button = pygame.Rect(width / 8, height / 2, width / 4, 50)
            play_x = medium_font.render("Play as X", True, black)
            pygame.draw.rect(screen, white, play_x_button)
            screen.blit(play_x, play_x.get_rect(center=play_x_button.center))

            play_o_button = pygame.Rect(5 * (width / 8), height / 2, width / 4, 50)
            play_o = medium_font.render("Play as O", True, black)
            pygame.draw.rect(screen, white, play_o_button)
            screen.blit(play_o, play_o.get_rect(center=play_o_button.center))

            click, _, _ = pygame.mouse.get_pressed()
            if click == 1:
                mouse = pygame.mouse.get_pos()
                if play_x_button.collidepoint(mouse):
                    time.sleep(0.2)
                    user = ttt.X
                elif play_o_button.collidepoint(mouse):
                    time.sleep(0.2)
                    user = ttt.O
        else:
            tile_size = 80
            tile_origin = (width / 2 - 1.5 * tile_size, height / 2 - 1.5 * tile_size)
            tiles = []
            for i in range(3):
                row = []
                for j in range(3):
                    rect = pygame.Rect(
                        tile_origin[0] + j * tile_size,
                        tile_origin[1] + i * tile_size,
                        tile_size,
                        tile_size,
                    )
                    pygame.draw.rect(screen, white, rect, 3)
                    if board[i][j] != ttt.EMPTY:
                        move = move_font.render(board[i][j], True, white)
                        screen.blit(move, move.get_rect(center=rect.center))
                    row.append(rect)
                tiles.append(row)

            game_over = ttt.terminal(board)
            current = ttt.player(board)

            if game_over:
                win = ttt.winner(board)
                label = "Game Over: Tie." if win is None else f"Game Over: {win} wins."
            elif user == current:
                label = f"Play as {user}"
            else:
                label = "Computer thinking..."

            title = large_font.render(label, True, white)
            screen.blit(title, title.get_rect(center=(width / 2, 30)))

            if user != current and not game_over:
                if ai_turn:
                    time.sleep(0.3)
                    move = ttt.minimax(board)
                    if move is not None:
                        board = ttt.result(board, move)
                    ai_turn = False
                else:
                    ai_turn = True

            click, _, _ = pygame.mouse.get_pressed()
            if click == 1 and user == current and not game_over:
                mouse = pygame.mouse.get_pos()
                for i in range(3):
                    for j in range(3):
                        if board[i][j] == ttt.EMPTY and tiles[i][j].collidepoint(mouse):
                            board = ttt.result(board, (i, j))

            if game_over:
                again_button = pygame.Rect(width / 3, height - 65, width / 3, 50)
                again = medium_font.render("Play Again", True, black)
                pygame.draw.rect(screen, white, again_button)
                screen.blit(again, again.get_rect(center=again_button.center))
                click, _, _ = pygame.mouse.get_pressed()
                if click == 1 and again_button.collidepoint(pygame.mouse.get_pos()):
                    time.sleep(0.2)
                    user = None
                    board = ttt.initial_state()
                    ai_turn = False

        pygame.display.flip()


if __name__ == "__main__":
    main()
