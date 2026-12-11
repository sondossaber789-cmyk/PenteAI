# Intelligent Pente Player (Minimax + Alpha-Beta + Heuristics)
AI310/CS361 - Fall 2026 - Project 4

## Team
| # | Name | ID | Role | Files (only edit these) | Branch |
|---|------|----|------|-------------------------|--------|
| 1 |  |  | Game Engine & Rules | `src/core/` | `member1-engine` |
| 2 |  |  | Move Generator & Ordering | `src/search/move_generator.py`, `move_ordering.py` | `member2-moves` |
| 3 |  |  | Heuristics | `src/heuristics/` | `member3-heuristics` |
| 4 |  |  | Minimax & Alpha-Beta | `src/search/minimax.py`, `alpha_beta.py`, `ai_player.py` | `member4-search` |
| 5 |  |  | GUI | `src/gui/`, `main.py` | `member5-gui` |
| 6 |  |  | Benchmarking & Report | `src/benchmarking/`, `docs/`, `results/` | `member6-report` |

## Run
```
pip install -r requirements.txt
python main.py
python -m src.benchmarking.run_experiments
```

## Rules of the repo
- Never push to `main`. Work on your own branch, then open a Pull Request; the team lead merges.
- Edit only your own files. Need a change in someone else's file? Ask them.
- Keep function names/signatures from the docstrings (they are the contract between members).
