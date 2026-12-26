"""Tic-Tac-Toe: you (X) against a Minimax computer player (O)."""

WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
        (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board):
    """Return 'X', 'O', 'draw', or None if the game is still going."""
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return "draw" if " " not in board else None


def legal_moves(board):
    return [i for i, cell in enumerate(board) if cell == " "]


def minimax(board, is_ai, depth=0, alpha=-100, beta=100):
    """Score a position for O. Quicker wins and slower losses score better."""
    result = winner(board)
    if result:
        return {"O": 10 - depth, "X": depth - 10, "draw": 0}[result]

    best = -100 if is_ai else 100
    for move in legal_moves(board):
        board[move] = "O" if is_ai else "X"
        score = minimax(board, not is_ai, depth + 1, alpha, beta)
        board[move] = " "
        if is_ai:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if beta <= alpha:  # alpha-beta pruning
            break
    return best


def best_move(board):
    def score(move):
        board[move] = "O"
        value = minimax(board, False, 1)
        board[move] = " "
        return value
    return max(legal_moves(board), key=score)


def show(board):
    cells = [c if c != " " else str(i + 1) for i, c in enumerate(board)]
    print()
    print("\n---+---+---\n".join(
        " " + " | ".join(cells[r:r + 3]) for r in (0, 3, 6)))
    print()


def main():
    board = [" "] * 9
    turn = "X"
    print("You are X. Enter a number from 1 to 9.")
    while not winner(board):
        if turn == "X":
            show(board)
            choice = input("Your move: ").strip()
            if choice not in [str(m + 1) for m in legal_moves(board)]:
                print("Invalid move, try again.")
                continue
            board[int(choice) - 1] = "X"
        else:
            move = best_move(board)
            board[move] = "O"
            print("Computer plays", move + 1)
        turn = "O" if turn == "X" else "X"

    show(board)
    print({"X": "You win!", "O": "You lose!", "draw": "It's a draw!"}[winner(board)])


if __name__ == "__main__":
    main()
