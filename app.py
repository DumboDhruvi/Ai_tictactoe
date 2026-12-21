"""Interactive Streamlit Web UI for AI Tic-Tac-Toe."""

from __future__ import annotations

import streamlit as st

import tictactoe as ttt


def _reset_game() -> None:
    st.session_state.board = ttt.initial_state()
    if st.session_state.human_player == ttt.O:
        move = ttt.choose_move(st.session_state.board, difficulty=st.session_state.difficulty)
        if move is not None:
            st.session_state.board = ttt.result(st.session_state.board, move)


def _record_result_if_over() -> None:
    if not ttt.terminal(st.session_state.board):
        return
    if st.session_state.get("scored_this_round"):
        return
    win = ttt.winner(st.session_state.board)
    if win is None:
        st.session_state.ties += 1
    elif win == st.session_state.human_player:
        st.session_state.wins += 1
    else:
        st.session_state.losses += 1
    st.session_state.scored_this_round = True


def main() -> None:
    st.set_page_config(page_title="AI Tic-Tac-Toe", page_icon="🎮", layout="centered")

    if "board" not in st.session_state:
        st.session_state.board = ttt.initial_state()
        st.session_state.human_player = ttt.X
        st.session_state.difficulty = "hard"
        st.session_state.wins = 0
        st.session_state.losses = 0
        st.session_state.ties = 0
        st.session_state.scored_this_round = False

    st.title("AI Tic-Tac-Toe")
    st.caption("Challenge an unbeatable alpha-beta pruned minimax AI — or practice on Easy / Medium.")

    with st.sidebar:
        st.header("Game Settings")
        chosen_player = st.radio("Play as", [ttt.X, ttt.O], horizontal=True)
        chosen_diff = st.selectbox("AI Difficulty", list(ttt.DIFFICULTIES), index=2)
        show_hints = st.checkbox("Show optimal move hints", value=False)
        if st.button("New Game", type="primary"):
            st.session_state.human_player = chosen_player
            st.session_state.difficulty = chosen_diff
            st.session_state.scored_this_round = False
            _reset_game()
            st.rerun()

    s1, s2, s3 = st.columns(3)
    s1.metric("Your Wins", st.session_state.wins)
    s2.metric("AI Wins", st.session_state.losses)
    s3.metric("Ties", st.session_state.ties)

    board = st.session_state.board
    game_over = ttt.terminal(board)

    if game_over:
        _record_result_if_over()
        win = ttt.winner(board)
        if win is None:
            st.info("Game Over: It's a tie!")
        elif win == st.session_state.human_player:
            st.success(f"Game Over: You win as {win}!")
        else:
            st.error(f"Game Over: AI wins as {win}!")
    else:
        st.write(f"**Current Turn:** `{ttt.player(board)}` (You are `{st.session_state.human_player}`)")

    hints = ttt.score_actions(board) if (show_hints and not game_over) else {}

    for r in range(3):
        cols = st.columns(3)
        for c in range(3):
            cell = board[r][c]
            if cell is not None:
                cols[c].button(cell, key=f"cell_{r}_{c}", disabled=True, use_container_width=True)
            else:
                hint_label = f" ({hints[(r, c)]:+d})" if (r, c) in hints else ""
                disabled = game_over or ttt.player(board) != st.session_state.human_player
                if cols[c].button(
                    f"·{hint_label}",
                    key=f"cell_{r}_{c}",
                    disabled=disabled,
                    use_container_width=True,
                ):
                    board = ttt.result(board, (r, c))
                    if not ttt.terminal(board):
                        ai_move = ttt.choose_move(board, difficulty=st.session_state.difficulty)
                        if ai_move is not None:
                            board = ttt.result(board, ai_move)
                    st.session_state.board = board
                    st.rerun()


if __name__ == "__main__":
    main()
