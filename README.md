# AI Tic-Tac-Toe

[![CI](https://github.com/DumboDhruvi/Ai_tictactoe/actions/workflows/ci.yml/badge.svg)](https://github.com/DumboDhruvi/Ai_tictactoe/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/DumboDhruvi/Ai_tictactoe)](https://github.com/DumboDhruvi/Ai_tictactoe/releases)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An unbeatable **Tic-Tac-Toe AI** powered by **alpha-beta pruned minimax**, featuring selectable difficulty levels (`easy`, `medium`, `hard`), move-evaluation hints, and three ways to play: **Streamlit web UI**, **zero-dependency CLI**, and **Pygame desktop GUI**.

---

## Features

- **Alpha-Beta Pruned Minimax (`tictactoe.py`)**: Provably optimal play — never loses from any reachable board state.
- **Difficulty Levels**: `easy` (random), `medium` (mixed), and `hard` (optimal alpha-beta minimax).
- **Move Evaluation API**: `score_actions(board)` computes exact utility (`+1` X win, `0` tie, `-1` O win) for every legal move.
- **Strict Input Validation**: `result()` protects board immutability and rejects out-of-bounds or occupied moves.
- **3 Interfaces**:
  - Interactive **Streamlit Web App** (`app.py`) with scoreboard & move hints.
  - Zero-dependency **Terminal CLI** (`cli.py`).
  - Classic **Pygame Desktop GUI** (`runner.py`), headless-safe on import.

---

## Quickstart

### 1. Clone & Install
```bash
git clone https://github.com/DumboDhruvi/Ai_tictactoe.git
cd Ai_tictactoe

# Terminal CLI works with Python stdlib alone!
# Optional Streamlit web UI:
pip install -e ".[ui]"

# Optional Pygame desktop GUI:
pip install -e ".[pygame]"
```

### 2. Play!
```bash
# Web UI (recommended)
streamlit run app.py

# Zero-dependency CLI
python3 cli.py --player X --difficulty hard

# Classic Pygame desktop window
python3 runner.py
```

---

## Project Structure

```text
Ai_tictactoe/
├── tictactoe.py             # Core engine & alpha-beta pruned minimax AI
├── app.py                   # Interactive Streamlit web UI (scoreboard + hints)
├── cli.py                   # Zero-dependency terminal game
├── runner.py                # Classic Pygame desktop GUI (headless-safe import)
├── OpenSans-Regular.ttf     # Bundled font for Pygame UI
├── tests/
│   └── test_tictactoe.py    # Offline tests (optimality, AI-vs-AI, AppTest)
├── .github/workflows/ci.yml # CI workflow (py_compile + pytest)
├── pyproject.toml           # Package metadata & optional dependencies
├── requirements.txt         # Minimal dependency notes
├── CHANGELOG.md             # Release history
└── LICENSE                  # MIT License
```

---

## Testing

```bash
python3 -m unittest discover tests -v
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.
