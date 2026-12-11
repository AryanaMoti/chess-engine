import chess
from engine import best_move

board = chess.Board()
print("Engine's first move:", best_move(board, 3))