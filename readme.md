# Othello Web App (Flask + ngrok)

## Overview

Build a simple two-player Othello game you and Martha can play remotely
via a browser.

------------------------------------------------------------------------

## Architecture

-   **Backend:** Flask (Python)
-   **Frontend:** HTML/CSS/JavaScript
-   **Sync:** Polling (simple)
-   **Exposure:** ngrok

------------------------------------------------------------------------

## Features

-   8x8 board
-   Turn-based play
-   Valid move detection
-   Piece flipping logic
-   Shared game state
-   Reset game

------------------------------------------------------------------------

## Project Structure

    /othello
      app.py
      templates/
        index.html
      static/
        script.js
        styles.css
      state.json (optional)

------------------------------------------------------------------------

## Backend (Flask)

### Endpoints

-   `GET /state` → returns board + turn
-   `POST /move` → submit move
-   `POST /reset` → reset game

### Basic Board Setup

``` python
board = [[0]*8 for _ in range(8)]
# 0 = empty, 1 = black, 2 = white
```

------------------------------------------------------------------------

## Game Logic

### Core Requirements

-   Check all 8 directions for valid moves
-   Flip opponent pieces when enclosed
-   Enforce turns

------------------------------------------------------------------------

## Frontend

-   Render grid
-   Click to send move
-   Poll `/state` every 1--2 seconds

------------------------------------------------------------------------

## ngrok Setup

Run Flask:

``` bash
python app.py
```

Expose it:

``` bash
ngrok http 5000
```

Share URL with Martha.

------------------------------------------------------------------------

## Optional Improvements

-   Highlight valid moves
-   Score display
-   Player identity system
-   Persistent storage (JSON or SQLite)
-   WebSockets instead of polling

------------------------------------------------------------------------

## Estimated Build Time

6--10 hours total

------------------------------------------------------------------------

## Notes

-   Keep first version simple
-   Focus on game logic + sync
-   Polish later

------------------------------------------------------------------------

Enjoy building and playing!
