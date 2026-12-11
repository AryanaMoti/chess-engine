import chess

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 300,
    chess.BISHOP: 300,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0,
}
# Bonus/penalty for each square, written as you'd see the board from White's side
# (top row = rank 8, bottom row = rank 1)
PAWN_TABLE = [
     0,  0,  0,  0,  0,  0,  0,  0,
    50, 50, 50, 50, 50, 50, 50, 50,
    10, 10, 20, 30, 30, 20, 10, 10,
     5,  5, 10, 25, 25, 10,  5,  5,
     0,  0,  0, 20, 20,  0,  0,  0,
     5, -5,-10,  0,  0,-10, -5,  5,
     5, 10, 10,-20,-20, 10, 10,  5,
     0,  0,  0,  0,  0,  0,  0,  0,
]

KNIGHT_TABLE = [
    -50,-40,-30,-30,-30,-30,-40,-50,
    -40,-20,  0,  0,  0,  0,-20,-40,
    -30,  0, 10, 15, 15, 10,  0,-30,
    -30,  5, 15, 20, 20, 15,  5,-30,
    -30,  0, 15, 20, 20, 15,  0,-30,
    -30,  5, 10, 15, 15, 10,  5,-30,
    -40,-20,  0,  5,  5,  0,-20,-40,
    -50,-40,-30,-30,-30,-30,-40,-50,
]

def evaluate(board):
    """Positive = good for White, negative = good for Black."""
    if board.is_checkmate():
        return -100000 if board.turn == chess.WHITE else 100000
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    score = 0

    # material
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    # position bonuses
    for piece_type, table in ((chess.PAWN, PAWN_TABLE), (chess.KNIGHT, KNIGHT_TABLE)):
        for sq in board.pieces(piece_type, chess.WHITE):
            score += table[chess.square_mirror(sq)]   # flip so rank 1 is at the bottom
        for sq in board.pieces(piece_type, chess.BLACK):
            score -= table[sq]

    return score

# The old version, kept so we can compare speed
def minimax_plain(board, depth):
    if depth == 0 or board.is_game_over():
        return evaluate(board)

    if board.turn == chess.WHITE:
        best = float("-inf")
        for move in board.legal_moves:
            board.push(move)
            best = max(best, minimax_plain(board, depth - 1))
            board.pop()
        return best
    else:
        best = float("inf")
        for move in board.legal_moves:
            board.push(move)
            best = min(best, minimax_plain(board, depth - 1))
            board.pop()
        return best


# NEW: minimax with alpha-beta pruning
def minimax(board, depth, alpha, beta):
    if depth == 0 or board.is_game_over():
        return evaluate(board)

    if board.turn == chess.WHITE:
        best = float("-inf")
        for move in board.legal_moves:
            board.push(move)
            best = max(best, minimax(board, depth - 1, alpha, beta))
            board.pop()
            alpha = max(alpha, best)
            if alpha >= beta:
                break          # prune: Black would never allow this branch
        return best
    else:
        best = float("inf")
        for move in board.legal_moves:
            board.push(move)
            best = min(best, minimax(board, depth - 1, alpha, beta))
            board.pop()
            beta = min(beta, best)
            if alpha >= beta:
                break          # prune: White would never allow this branch
        return best


def best_move(board, depth):
    best = None
    white = board.turn == chess.WHITE
    best_score = float("-inf") if white else float("inf")
    alpha = float("-inf")
    beta = float("inf")

    for move in board.legal_moves:
        board.push(move)
        score = minimax(board, depth - 1, alpha, beta)
        board.pop()
        if white and score > best_score:
            best_score = score
            best = move
            alpha = max(alpha, score)
        elif not white and score < best_score:
            best_score = score
            best = move
            beta = min(beta, score)
    return best
