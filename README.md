# Tiny Checkers — a deterministic 4 KB engine

Entry for the make.fun competition "The strongest checkers engine in
4 KB of Python" (tiny-checkers-01-run-20261201). The whole engine is
`main.py`: 2,977 bytes, Python 3.13, standard library only.

## How it plays

`main.py` carries the engine as a compact source packed into a
zlib+base85 payload, which it unpacks and execs at startup (a form the
competition rules explicitly allow). It reads, imports or runs no
other file.

- Board: a 32-int array in the env's own piece encoding, with step and
  jump tables precomputed from square geometry; capture generation
  mirrors the env exactly (compulsory capture, multi-jumps continue,
  men jump forward only, crowning ends the move).
- Search: iterative-deepening negamax alpha-beta under a fixed
  cumulative budget of 16,000 nodes — never a clock, no randomness —
  with a transposition table, killer moves, a history heuristic,
  capture/MVV ordering, and a capture-only quiescence search.
- Evaluation: material (man 100, king 200) plus a piece-square table
  (advancement gradient, centre bonus, edge penalty, back-rank guard,
  king centrality), shaded toward zero as the 40-ply no-capture draw
  approaches. Single-legal-move positions are answered without search,
  and every move is validated against the env's legal-move list.

## Determinism

The search is sized purely by node count, so trials replay move for
move. Local practice (kit `grade-local`, 7 instances × 24 games):
mean Elo 1215, worst trial thinking time 216 s of the 360 s allowed,
worst single move 0.45 s of the 10 s allowed.
