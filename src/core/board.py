"""MEMBER 1 - Game Engine & Rules Core.
Contract (others rely on these names, do NOT rename without telling the team):

class Board:
    size = 19
    grid[r][c]            -> 0 empty, 1 = White, 2 = Black
    current_player        -> 1 or 2
    captures              -> {1: int, 2: int}  (stones captured BY each player)
    place(r, c)           -> bool   # validates, places, applies captures, switches turn
    copy()                -> Board  # deep copy used by the search
    undo()                -> None   # optional, if you implement make/unmake instead of copy
    winner()              -> 0 (none) | 1 | 2 | 3 (draw)   # 5-in-row or 10 captured
    is_terminal()         -> bool
    stones()              -> list[(r, c)]   # occupied cells (used by move generator)
"""


class Board:
    size = 19

    def __init__(self):
        # TODO (Member 1)
        raise NotImplementedError
