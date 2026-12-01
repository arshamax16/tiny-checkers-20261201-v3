# Tiny Checkers v3 — endgame book

The strongest checkers engine in 4 KB of Python: bitboard PVS + transposition
table + killer moves, house-style piece-square eval (man 100, king 130),
fixed 8000-node budget per move — plus an endgame book for kings-only
positions: equal kings are a known draw, and with more kings the engine
traps the lone kings by cutting off their escape squares.

`main.py` alone is the engine (Python 3.13 stdlib only). It plays the house
ladder through the env at `MAKEFUN_ENV_URL`, deterministic: fixed node
budget, no clock, no unseeded randomness.

Built for make.fun competition `tiny-checkers-01-run-20261201`.
