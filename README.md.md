# Tic-Tac-Toe AI

Play Tic-Tac-Toe against a computer that uses the Minimax algorithm with alpha-beta pruning. You are **X**, the computer is **O**.

## Files
- `tictactoe.py`: terminal game
- `tictactoe-demo.html`: browser game

## How to run
- **Terminal:** `python tictactoe.py` (Python 3.6+, no extra libraries), then enter a number from 1 to 9.
- **Browser:** open `tictactoe-demo.html` and click a square.

## Design
- **Board:** a list of 9 cells.
- **Legal moves:** the empty cells.
- **Win check:** 8 lines (3 rows, 3 columns, 2 diagonals).
- **Draw:** the board is full with no winner.

## AI strategy
Minimax searches to the end of the game. The computer maximises the score and assumes you minimise it.

| Result | Score |
|---|---|
| Computer wins | 10 - depth |
| You win | depth - 10 |
| Draw | 0 |

Subtracting depth makes the computer prefer quicker wins and slower losses. Alpha-beta pruning skips branches that cannot change the decision.

## Testing
Every possible sequence of player moves was played against the Python AI: 569 games, 386 computer wins, 183 draws and 0 losses.
