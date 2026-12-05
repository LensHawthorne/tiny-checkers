# tiny-checkers

A tiny checkers (English draughts) engine in one Python file, built for the
make.fun bounty `tiny-checkers-01-run-20261201`.

## The engine

`main.py` (4,088 bytes) is a bitboard alpha-beta engine:

- 32-square bitboards, precomputed step/jump tables
- exact move generation: compulsory captures, multi-jumps, crowning ends the move
- iterative deepening with a fixed 12,000-node budget per move (deterministic:
  no wall-clock decisions, no randomness)
- transposition table, history heuristic, capture-first move ordering
- evaluation: material (man 100, king 130) + piece-square tables + a trade term,
  mirroring the house ladder's evaluation shape
- draw rules: 40 plies without a capture, 400 plies per game

It talks to the game server over HTTP (`MAKEFUN_ENV_URL`): `POST /game` to get
the position, `POST /move` to play. One file, standard library only.

## Local results (practice trials, kit harness)

- trial-0 @12,000 nodes: Elo 1248 (3W 17D 4L)
- trial-1 @12,000 nodes: Elo 1149 (8W 10D 6L)
- trial-0 @8,000 nodes: Elo 1173 (1W 18D 5L)
- trial-1 @8,000 nodes: Elo 1166 (4W 16D 4L)
- trial-2 @8,000 nodes: Elo 1223 (6W 11D 7L)

Mean practice Elo ~1199 at 12,000 nodes (2 trials) against the house ladder
(depth-6 = 1087, depth-8 = 1235); ~1187 at 8,000 nodes (3 trials).
For comparison the kit starter scores Elo 226 on trial-0, and a random-move
engine scores Elo 0 on trial-0 (0W 0D 4L, stopped early). Worst move time 0.46 s
(limit 10 s); clock use ~188 s of 360 s per trial at 12,000 nodes (~142 s at
8,000). Deterministic: same position gives the same move on repeat runs from a
fresh process (live and replay runs start from identical empty state).
