"""MEMBER 4 - single entry point used by the GUI and the benchmarks.
The GUI never calls minimax/alpha_beta directly.
"""
from .minimax import minimax_search
from .alpha_beta import alphabeta_search


def get_ai_move(board, player, depth, heuristic, use_pruning=True):
    """Returns (move, stats). Difficulty = depth (e.g. Easy=1-2, Hard=3-4)."""
    search = alphabeta_search if use_pruning else minimax_search
    return search(board, player, depth, heuristic)
