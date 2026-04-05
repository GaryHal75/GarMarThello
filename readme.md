# GarMarThello

A simple two-player Othello web app built with Flask, HTML, CSS, and JavaScript. It works on desktop and mobile, supports local network play, and includes an in-app rules panel for quick reference.

## Features

- 8x8 Othello board
- Turn-based move enforcement
- Valid move detection with highlighted move markers
- Automatic piece flipping
- Score display and turn indicator
- Reset game button
- Mobile-friendly tap controls
- Rules panel built into the UI
- Polling-based shared state for remote play on the same network

## Project Structure

```text
GarMarThello/
  app.py
  requirements.txt
  readme.md
  templates/
    index.html
  static/
    script.js
    styles.css
```

## Requirements

- Python 3.12+
- Flask 3.0.3

## Environment Setup

This project uses a local `.env` file for configuration and keeps it out of git.

Example values:

```env
SECRET_KEY=replace-with-a-secret-key
HOST=0.0.0.0
PORT=5021
FLASK_DEBUG=true
```

The tracked example file is `.env.example`. The real `.env` file is ignored by `.gitignore`.

## Run Locally

Create and activate the virtual environment if needed:

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
python app.py
```

Open it in a browser:

- On the same computer: `http://127.0.0.1:5021`
- On your phone or another device on the same Wi-Fi: `http://YOUR-LAN-IP:5021`

## API Endpoints

- `GET /state` returns the current board, turn, score, winner, and valid moves
- `POST /move` submits a move with JSON like `{"row": 2, "col": 3}`
- `POST /reset` resets the board to the starting position

## How It Works

- Black moves first
- A move must capture at least one opponent piece
- Captured pieces are flipped automatically
- If a player has no valid move, that turn is skipped
- The game ends when neither player can move
- The player with more pieces on the board wins

## Notes

- The frontend polls `/state` every 3 seconds
- The board uses button elements, so it works with mouse clicks and phone taps
- This is a development-friendly setup intended for simple personal play rather than production deployment
