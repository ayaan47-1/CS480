import sys

STUDENT_LAST = "Khan"
STUDENT_FIRST = "Ayaan"
A_NUMBER = "A20505209"

# board positions 1-9 mapped rowwise
WIN_LINES = [
    (1,2,3),(4,5,6),(7,8,9),  # rows
    (1,4,7),(2,5,8),(3,6,9),  # cols
    (1,5,9),(3,5,7)           # diags
]

def print_header(algo_label, first_label, mode_label):
    print(f"{STUDENT_LAST}, {STUDENT_FIRST}, {A_NUMBER} solution:")
    print(f"Algorithm: {algo_label}")
    print(f"First: {first_label}")
    print(f"Mode: {mode_label}")
    print()

def print_board(board):
    def cell(i):
        v = board.get(i, None)
        return v if v in ("X","O") else " "
    rows = [
        f" {cell(1)} | {cell(2)} | {cell(3)} ",
        "---+---+---",
        f" {cell(4)} | {cell(5)} | {cell(6)} ",
        "---+---+---",
        f" {cell(7)} | {cell(8)} | {cell(9)} "
    ]
    print("\n".join(rows))
    print()

def winner(board):
    for a,b,c in WIN_LINES:
        if board.get(a)==board.get(b)==board.get(c) and board.get(a) in ("X","O"):
            return board.get(a)
    if all(board.get(i) in ("X","O") for i in range(1,10)):
        return "TIE"
    return None

def available_moves(board):
    return [i for i in range(1,10) if board.get(i) not in ("X","O")]

def opponent(mark):
    return "O" if mark=="X" else "X"

# tuple based helpers
def board_to_key(board):
    """Convert dict board {1..9->'X'/'O'/None} to a 9-tuple."""
    return tuple(board.get(i) if board.get(i) in ("X","O") else None for i in range(1, 10))

def key_available_moves(key):
    """Return sorted list of open positions (1..9) for a tuple board key."""
    return [i+1 for i, v in enumerate(key) if v not in ("X","O")]

def key_winner(key):
    """Winner check on tuple board key; returns 'X', 'O', 'TIE', or None."""
    for a,b,c in WIN_LINES:
        va, vb, vc = key[a-1], key[b-1], key[c-1]
        if va == vb == vc and va in ("X","O"):
            return va
    if all(v in ("X","O") for v in key):
        return "TIE"
    return None

def minimax_fast(key, to_move, ai_mark, cache, counter):
    """
    key: 9-tuple board
    to_move: 'X' or 'O'
    ai_mark: maximizing player mark
    cache: dict mapping (key, to_move, ai_mark) -> (score, best_move)
    counter: single-item list used as mutable int to count expanded nodes
    Returns (score, best_move)
    """
    k = (key, to_move, ai_mark)
    if k in cache:
        return cache[k]

    # count this node as expanded (cache miss)
    counter[0] += 1

    term = key_winner(key)
    if term is not None:
        if term == "TIE":
            res = (0, None)
        else:
            res = ((1 if term == ai_mark else -1), None)
        cache[k] = res
        return res

    moves = key_available_moves(key)  # already sorted 1-9
    best_move = None

    if to_move == ai_mark:  # maximizing
        best_score = -10
        for m in moves:
            lst = list(key)
            lst[m-1] = to_move
            child = tuple(lst)
            sc, _ = minimax_fast(child, opponent(to_move), ai_mark, cache, counter)
            if sc > best_score:
                best_score = sc
                best_move = m
        res = (best_score, best_move)
    else:  # minimizing
        best_score = 10
        for m in moves:
            lst = list(key)
            lst[m-1] = to_move
            child = tuple(lst)
            sc, _ = minimax_fast(child, opponent(to_move), ai_mark, cache, counter)
            if sc < best_score:
                best_score = sc
                best_move = m
        res = (best_score, best_move)

    cache[k] = res
    return res

def parse_args(argv):
    if len(argv) != 4:
        print("ERROR: Not enough/too many/illegal input arguments.")
        sys.exit(1)
    _, algo_s, first_s, mode_s = argv
    # validating
    if algo_s not in ("1","2"):
        print("ERROR: Not enough/too many/illegal input arguments.")
        sys.exit(1)
    if first_s not in ("X","O"):
        print("ERROR: Not enough/too many/illegal input arguments.")
        sys.exit(1)
    if mode_s not in ("1","2"):
        print("ERROR: Not enough/too many/illegal input arguments.")
        sys.exit(1)
    algo = int(algo_s)
    first = first_s
    mode = int(mode_s)
    return algo, first, mode

def mode_labels(mode):
    return "human versus computer" if mode==1 else "computer versus computer"

def algo_label(algo):
    return "MiniMax" if algo==1 else "MiniMax with alpha-beta pruning"

def prompt_human(mark, board):
    moves = available_moves(board)
    moves_str = ", ".join(str(m) for m in moves)
    while True:
        try:
            inp = input(f"{mark}’s move. What is your move (possible moves at the moment are: {moves_str} | enter 0 to exit the game)? ")
            move = int(inp)
        except Exception:
            continue
        if move == 0:
            return 0
        if move in moves:
            return move
        

def computer_move(board, comp_mark, algo):
    key = board_to_key(board)
    cache = {}
    counter = [0]  # counts expanded nodes (cache misses),
    score, move = minimax_fast(key, comp_mark, comp_mark, cache, counter)
    nodes = counter[0]
    print(f"{comp_mark}’s selected move: {move}. Number of search tree nodes generated: {nodes}")
    board[move] = comp_mark

def main():
    algo, first, mode = parse_args(sys.argv)

    # enforcing: in mode 1 human is X and computer is O
    if mode == 1 and first not in ("X","O"):
        print("ERROR: Not enough/too many/illegal input arguments.")
        sys.exit(1)

    print_header(algo_label(algo), first, mode_labels(mode))

    board = {i: None for i in range(1,10)}
    human_mark = "X" if mode==1 else None
    comp_X = True if mode==2 else False

    if mode == 1:
        # human is X, computer is O
        human_mark = "X"
        comp_mark = "O"
    else:
        # comp vs comp
        pass

    # empty board shown if hum vs comp
    if mode == 1:
        print_board(board)

    to_move = first  

    while True:
        term = winner(board)
        if term is not None:
            if term == "TIE":
                print("TIE")
            else:
                print(f"{term} WON")
                print(f"{opponent(term)} LOST")
            break

        if mode == 1:
            if to_move == "X":
                mv = prompt_human("X", board)
                if mv == 0:
                    print("Game terminated by user.")
                    break
                board[mv] = "X"
                print_board(board)
            else:
                if algo != 1:
                    pass
                computer_move(board, "O", algo)
                print_board(board)
        else:
            computer_move(board, to_move, algo)
            print_board(board)

        to_move = opponent(to_move)

if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        raise