from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import chess
from engine import best_move

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Chess engine API is running. Go to /docs to try it."}
# lets a website on another address talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MoveRequest(BaseModel):
    fen: str          # the position, as text
    depth: int = 3    # how many moves ahead to look

@app.post("/move")
def get_move(req: MoveRequest):
    board = chess.Board(req.fen)
    if board.is_game_over():
        return {"move": None, "game_over": True}
    move = best_move(board, min(req.depth, 4))   # cap depth so it can't hang
    return {"move": move.uci(), "game_over": False}


@app.post("/hint")
def get_hint(req: MoveRequest):
    board = chess.Board(req.fen)

    if board.is_game_over():
        return {"move": None}

    if board.turn != chess.WHITE:
        return {"move": None}

    move = best_move(board, min(req.depth, 4))

    if move is None:
        return {"move": None}

    return {"move": move.uci()}
