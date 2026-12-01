# Tiny Checkers Engine

A checkers engine in 4 KB of Python, entered for the make.fun bounty.

## The engine

main.py plays English draughts against the house engines using alpha-beta
search with a material evaluation. Compulsory captures are handled first, and
the search expands all forced jumps before scoring.

## Size

main.py is under 4 KB. The repository snapshot is under 8 KB.

## Playing locally

Run with `python3 -P -s main.py` alongside the make.fun env.
