# Changelog

All notable changes to **Ai_tictactoe** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-21

### Added
- Alpha-beta pruning inside `minimax()` for significantly faster optimal search.
- `choose_move(board, difficulty=...)` supporting `easy`, `medium`, and `hard`.
- `score_actions(board)` move-evaluation API and `format_board(board)` ASCII renderer.
- Zero-dependency terminal CLI (`cli.py`) and interactive Streamlit web UI (`app.py`) with scoreboard and move hints.
- Offline test suite (`tests/test_tictactoe.py`) proving minimax optimality (AI vs AI ties, unbeatable against random opponents as both X and O) plus optional Streamlit `AppTest` smoke test.
- `.github/workflows/ci.yml`, MIT `LICENSE`, `README.md`, `pyproject.toml`, `.gitignore`, and `CHANGELOG.md`.

### Fixed
- Added bounds and occupied-cell validation to `result()`.
- Removed unused `import math` and variable shadowing of `player` in `winner()`.
- Wrapped `runner.py` in `main()` with optional `pygame` guard so importing is headless-safe.
