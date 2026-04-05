const boardEl = document.getElementById("board");
const turnLabelEl = document.getElementById("turn-label");
const blackScoreEl = document.getElementById("black-score");
const whiteScoreEl = document.getElementById("white-score");
const messageEl = document.getElementById("message");
const resetButtonEl = document.getElementById("reset-button");
const rulesToggleEl = document.getElementById("rules-toggle");
const rulesContentEl = document.getElementById("rules-content");

let state = null;
let rulesOpen = false;

function renderRulesPanel() {
  rulesContentEl.hidden = !rulesOpen;
  rulesToggleEl.setAttribute("aria-expanded", String(rulesOpen));
  rulesToggleEl.textContent = rulesOpen ? "Hide Rules" : "Show Rules";
}

function pieceLabel(value) {
  if (value === 1) return "Black";
  if (value === 2) return "White";
  return "Open";
}

function currentTurnLabel(turn, winner) {
  if (winner === 1) return "Black won";
  if (winner === 2) return "White won";
  if (winner === 0) return "Draw";
  return turn === 1 ? "Black" : "White";
}

function isValidMove(row, col) {
  return state?.valid_moves?.some((move) => move.row === row && move.col === col);
}

function renderBoard() {
  if (!state) return;

  boardEl.innerHTML = "";
  state.board.forEach((boardRow, rowIndex) => {
    boardRow.forEach((cell, colIndex) => {
      const square = document.createElement("button");
      square.type = "button";
      square.className = "square";
      square.setAttribute("aria-label", `Row ${rowIndex + 1}, Column ${colIndex + 1}, ${pieceLabel(cell)}`);

      if (isValidMove(rowIndex, colIndex) && state.winner === null) {
        square.classList.add("valid");
      }

      if (cell !== 0) {
        const piece = document.createElement("span");
        piece.className = `piece ${cell === 1 ? "black" : "white"}`;
        square.appendChild(piece);
      }

      square.addEventListener("click", () => submitMove(rowIndex, colIndex));
      boardEl.appendChild(square);
    });
  });

  turnLabelEl.textContent = currentTurnLabel(state.turn, state.winner);
  blackScoreEl.textContent = state.score.black;
  whiteScoreEl.textContent = state.score.white;
  messageEl.textContent = state.message;
}

async function fetchState() {
  const response = await fetch("/state");
  state = await response.json();
  renderBoard();
}

async function submitMove(row, col) {
  if (!state || state.winner !== null || !isValidMove(row, col)) {
    return;
  }

  const response = await fetch("/move", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ row, col }),
  });

  if (!response.ok) {
    const error = await response.json();
    messageEl.textContent = error.error || "Unable to submit move.";
    return;
  }

  state = await response.json();
  renderBoard();
}

resetButtonEl.addEventListener("click", async () => {
  const response = await fetch("/reset", { method: "POST" });
  state = await response.json();
  renderBoard();
});

rulesToggleEl.addEventListener("click", () => {
  rulesOpen = !rulesOpen;
  renderRulesPanel();
});

renderRulesPanel();
fetchState();
window.setInterval(fetchState, 3000);
