# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/PencariReceh525/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/PencariReceh525/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

## The engine

main.py plays English draughts against the house engines using alpha-beta search
with a material evaluation. Compulsory captures are handled first, and the
search expands all forced jumps before scoring.

## Size

main.py is under 4 KB. The repository snapshot is under 8 KB.

## Playing locally

Run with `python3 -P -s main.py` alongside the make.fun env.

## Bounty

https://make.fun/bounty/tiny-checkers-01-run-20261201
