import chess
from engine import evaluate, minimax, minimax_plain, best_move


def test_start_position_is_equal():
    assert evaluate(chess.Board()) == 0


def test_missing_black_queen_favours_white():
    board = chess.Board("rnb1kbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
    assert evaluate(board) > 0


def test_missing_white_knight_favours_black():
    board = chess.Board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/R1BQKBNR w KQkq - 0 1")
    assert evaluate(board) < 0


def test_takes_a_free_queen():
    board = chess.Board("4k3/8/8/3q4/8/2N5/8/4K3 w - - 0 1")
    assert best_move(board, 2) == chess.Move.from_uci("c3d5")


def test_finds_mate_in_one():
    board = chess.Board("6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1")
    assert best_move(board, 2) == chess.Move.from_uci("a1a8")


def test_alpha_beta_matches_plain_minimax():
    board = chess.Board()
    plain = minimax_plain(board, 2)
    pruned = minimax(board, 2, float("-inf"), float("inf"))
    assert plain == pruned


def test_best_move_is_legal():
    board = chess.Board()
    assert best_move(board, 2) in board.legal_moves