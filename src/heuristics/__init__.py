from . import heuristic_1, heuristic_2

# name shown in the GUI -> evaluation function
HEURISTICS = {
    "Heuristic 1": heuristic_1.evaluate,
    "Heuristic 2": heuristic_2.evaluate,
}
