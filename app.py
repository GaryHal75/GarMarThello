from __future__ import annotations

import os
from copy import deepcopy
from pathlib import Path

from flask import Flask, jsonify, render_template, request

BOARD_SIZE = 8
EMPTY = 0
BLACK = 1
WHITE = 2
DIRECTIONS = (
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
)

BASE_DIR = Path(__file__).resolve().parent


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "local-dev-secret")


def initial_state() -> dict:
    board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    center = BOARD_SIZE // 2
    board[center - 1][center - 1] = WHITE
    board[center][center] = WHITE
    board[center - 1][center] = BLACK
    board[center][center - 1] = BLACK
    return {"board": board, "turn": BLACK, "winner": None, "message": "Black to move."}


game_state = initial_state()


def is_on_board(row: int, col: int) -> bool:
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def opponent(player: int) -> int:
    return WHITE if player == BLACK else BLACK


def get_flips(board: list[list[int]], row: int, col: int, player: int) -> list[tuple[int, int]]:
    if not is_on_board(row, col) or board[row][col] != EMPTY:
        return []

    captured: list[tuple[int, int]] = []
    other = opponent(player)

    for d_row, d_col in DIRECTIONS:
        path: list[tuple[int, int]] = []
        current_row = row + d_row
        current_col = col + d_col

        while is_on_board(current_row, current_col) and board[current_row][current_col] == other:
            path.append((current_row, current_col))
            current_row += d_row
            current_col += d_col

        if path and is_on_board(current_row, current_col) and board[current_row][current_col] == player:
            captured.extend(path)

    return captured


def valid_moves(board: list[list[int]], player: int) -> list[dict]:
    moves = []
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            flips = get_flips(board, row, col, player)
            if flips:
                moves.append({"row": row, "col": col, "flips": len(flips)})
    return moves


def score(board: list[list[int]]) -> dict:
    black = sum(cell == BLACK for board_row in board for cell in board_row)
    white = sum(cell == WHITE for board_row in board for cell in board_row)
    return {"black": black, "white": white}


def summarize_state() -> dict:
    board = game_state["board"]
    current_turn = game_state["turn"]
    current_moves = valid_moves(board, current_turn)
    other_player = opponent(current_turn)

    if current_moves:
        winner = None
        message = f'{"Black" if current_turn == BLACK else "White"} to move.'
    else:
        other_moves = valid_moves(board, other_player)
        if other_moves:
            game_state["turn"] = other_player
            current_turn = other_player
            current_moves = other_moves
            winner = None
            message = (
                f'No valid moves for {"Black" if other_player == WHITE else "White"}. '
                f'{"Black" if current_turn == BLACK else "White"} plays again.'
            )
        else:
            totals = score(board)
            if totals["black"] > totals["white"]:
                winner = BLACK
                message = "Black wins."
            elif totals["white"] > totals["black"]:
                winner = WHITE
                message = "White wins."
            else:
                winner = 0
                message = "Game ends in a draw."
            game_state["winner"] = winner

    game_state["message"] = message
    return {
        "board": deepcopy(board),
        "turn": current_turn,
        "winner": game_state.get("winner"),
        "message": message,
        "valid_moves": [{"row": move["row"], "col": move["col"]} for move in current_moves],
        "score": score(board),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/state")
def get_state():
    return jsonify(summarize_state())


@app.post("/move")
def make_move():
    if game_state.get("winner") is not None:
        return jsonify({"error": "The game is over. Reset to start a new one."}), 400

    payload = request.get_json(silent=True) or {}
    row = payload.get("row")
    col = payload.get("col")

    if not isinstance(row, int) or not isinstance(col, int):
        return jsonify({"error": "row and col must be integers."}), 400

    current_turn = game_state["turn"]
    flips = get_flips(game_state["board"], row, col, current_turn)
    if not flips:
        return jsonify({"error": "Invalid move."}), 400

    board = game_state["board"]
    board[row][col] = current_turn
    for flip_row, flip_col in flips:
        board[flip_row][flip_col] = current_turn

    game_state["turn"] = opponent(current_turn)
    game_state["winner"] = None
    return jsonify(summarize_state())


@app.post("/reset")
def reset_game():
    global game_state
    game_state = initial_state()
    return jsonify(summarize_state())


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    debug = os.environ.get("FLASK_DEBUG", "true").lower() == "true"
    app.run(
        host=host,
        port=port,
        debug=debug,
        load_dotenv=False,
        exclude_patterns=[".venv/*", ".venv/**"],
    )
