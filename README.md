# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vip-mts/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vip-mts/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of
Python 3.13, standard library only. It plays the house ladder through
the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

## How it works

- 64-bit bitboards, one int per colour (white stored rotated 180°, so
  both sides move the same way, +7/+9).
- Full move generation: compulsory captures, multi-jumps, crowning
  ends the move, verified move-for-move against the env's referee.
- Negamax alpha-beta with a transposition table, killer moves and a
  history table, iterative deepening to a FIXED node budget (never a
  clock), quiescence through every forced capture.
- Evaluation: material (man 100, king 200), piece-square terms for men
  (advancement, centre, back-rank guard) and kings (centralisation),
  mobility, and a trade term that rewards being ahead as pieces leave.
- The 40-ply no-capture draw is in the search: a leaf's score fades
  to a draw as the quiet count approaches 40.

Deterministic: fixed node counts, no wall clock, no unseeded
randomness — a replay plays the same moves.

## License

MIT. See `LICENSE`.
