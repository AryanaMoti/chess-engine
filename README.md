# Chess Engine

A chess engine written from scratch in Python, served through a web API and playable in the browser. You play White and the engine replies as Black.

![Tests](https://github.com/AryanaMoti/chess-engine/actions/workflows/tests.yml/badge.svg)

![Screenshot](screenshot.png)

## Features

- Engine that looks ahead using **minimax with alpha-beta pruning**
- Evaluation based on **material and piece-square tables**
- **FastAPI** backend with a `/move` endpoint
- Browser interface: click a piece, see its legal moves, click to move
- **Undo**, **Restart** and **Quit (resign)** buttons
- **7 automated tests** with pytest, run on every push with GitHub Actions

## How it works

| Part | What it does |
|------|--------------|
| `engine.py` | Evaluation function, minimax, alpha-beta pruning and move selection |
| `api.py` | FastAPI server. Takes a position as a FEN string and returns the engine's move |
| `frontend/index.html` | The chessboard in the browser. Sends the position to the API after each of your moves |
| `test_engine.py` | Unit tests for the engine |

### The engine

1. **Evaluation**: scores a position as a number (positive = White ahead, negative = Black ahead). It adds up material (pawn 100, knight and bishop 300, rook 500, queen 900) plus bonuses for well-placed pawns and knights.
2. **Minimax**: looks several moves ahead, assuming both sides play their best. White picks the highest score and Black picks the lowest.
3. **Alpha-beta pruning**: skips branches that can't change the final decision. It gives the same answer as plain minimax, only faster. In a depth-3 test from the start position it was roughly 12x quicker.

The server is stateless: every request carries the full position as a FEN string, and the engine replies with a move like `e2e4`.

## Run it locally

You need Python 3.11 or newer.

```
git clone https://github.com/AryanaMoti/chess-engine
cd chess-engine
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn api:app --reload
```

On Mac or Linux, activate with `source venv/bin/activate` instead.

Then open `frontend/index.html` in your browser and play. The server must be running while you play.

To check the API, go to `http://127.0.0.1:8000/docs`.

## Run the tests

```
pytest
```

The tests check that:
- The evaluation is correct for equal and unequal positions
- The engine captures a free queen
- The engine finds a mate in one
- Alpha-beta pruning returns the same score as plain minimax
- The engine only ever picks legal moves

## Built with

- Python
- [python-chess](https://python-chess.readthedocs.io/) for the rules and legal move generation
- FastAPI and uvicorn
- JavaScript and [chess.js](https://github.com/jhlywa/chess.js) for the browser board
- pytest and GitHub Actions

## What I learned

- How minimax and alpha-beta pruning search a game tree
- Designing an evaluation function, and why material alone plays badly
- Building a small REST API and connecting it to a frontend
- Separating the engine from the interface so each can be tested on its own
- Writing unit tests and running them automatically with CI

## Limitations and ideas for the future

- Piece-square tables only cover pawns and knights so far
- Add move ordering so pruning cuts off even more of the search
- Add iterative deepening and a time limit per move
- Add an opening book
- Host the API so there is a playable live demo
- Let the player choose Black
