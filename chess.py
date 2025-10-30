# 1. VALIDATED CONSTANT: Strictly limited to only "pawn" and "rook"
# All input pieces (white or black) must match one of these two types.
VALID_PIECES = {"pawn", "rook"}
# CONSTANT for the maximum number of pieces allowed on the board (1 White + max 15 Black)
MAX_PIECES = 16

cols = ["a", "b", "c", "d", "e", "f", "g", "h"]
rows = ["1", "2", "3", "4", "5", "6", "7", "8"]

# Create an empty board
Board = {}
for c in cols:
    for r in rows:
        Board[c + r] = None

# 2. Movement Logic

def rook_moves(start, black_pieces):
    """
    Finds all black pieces the rook can capture.
    Rooks move up, down, left, or right until blocked by the first piece.
    """
    moves = set()
    col, row = start[0], start[1]

    # Directions: right, left, up, down
    try:
        col_index = cols.index(col)
        row_index = rows.index(row)
    except ValueError:

        return moves

    # Right (c + 1 to end)
    for c in cols[col_index + 1:]:
        sq = c + row
        if sq in black_pieces:
            moves.add(sq)
            break  # Stops movement after the first piece is encountered

    # Left (start to c - 1)
    for c in reversed(cols[:col_index]):
        sq = c + row
        if sq in black_pieces:
            moves.add(sq)
            break # Stops movement after the first piece is encountered

    # Up (r + 1 to end)
    for r in rows[row_index + 1:]:
        sq = col + r
        if sq in black_pieces:
            moves.add(sq)
            break # Stops movement after the first piece is encountered

    # Down (start to r - 1)
    for r in reversed(rows[:row_index]):
        sq = col + r
        if sq in black_pieces:
            moves.add(sq)
            break # Stops movement after the first piece is encountered

    return moves


def pawn_moves(start):
    """
    Finds diagonal capture squares for a white pawn (always moving up).
    Pawns capture one step diagonally forward.
    """
    moves = set()
    col, row = start[0], start[1]

    try:
        col_index = cols.index(col)
        row_index = rows.index(row)
    except ValueError:
    
        return moves

    # Forward direction is higher row number
    if row_index < 7: # Cannot move off the board (row 8)
        next_row = rows[row_index + 1]
        
        # Left-forward (check bounds: col > 0)
        if col_index > 0:
            moves.add(cols[col_index - 1] + next_row)
            
        # Right-forward (check bounds: col < 7)
        if col_index < 7:
            moves.add(cols[col_index + 1] + next_row)

    return moves


def find_captures(piece, square, black_pieces):
    """
    Checks if the white piece can capture any black pieces using its movement logic.
    """
    if piece == "rook":
        # depending on the piece type,calls the right move function
        possible_moves = rook_moves(square, black_pieces)
    elif piece == "pawn":
        # Note: Pawn movement logic is independent of other pieces (only calculates target squares)
        possible_moves = pawn_moves(square)
    else:
        # Failsafe: Should not be reached due to validation in get_white_piece
        return []

    captures = []
    for move in possible_moves:
        # Check if a target square contains a black piece
        if move in black_pieces:
            captures.append((black_pieces[move], move))
    return captures

# 3. Input Handling (VALIDATED AND LIMITED)

def get_white_piece(occupied):
    """
    Asks user for the single white piece, validates its type and placement.
    """
    while True:
        user_input = input("Enter white piece (e.g., 'rook a1'): ").strip().lower()
        parts = user_input.split()

        if len(parts) != 2:
            print(" Use format: piece square (e.g., 'pawn a5')")
            continue

        piece, square = parts

        # VALIDATION: Check piece type (must be pawn or rook)
        if piece not in VALID_PIECES:
            print(f" Invalid piece type '{piece}'. Only 'pawn' or 'rook' allowed.")
            continue
        # VALIDATION: Check square existence
        if square not in Board:
            print(" Invalid square. Use a1–h8.")
            continue
        # VALIDATION: Check square availability
        if square in occupied:
            print(" That square is already taken.")
            continue
        occupied.add(square) # marks the squares as taken
        Board[square] = piece
        return piece, square # returns validated piece and square

def get_black_pieces(occupied):
    """
    Asks the user to enter black pieces, validates input, and enforces MAX_PIECES.
    """
    black_pieces = {}#  black_pieces is a dict {square: piece_type}
    print("\nEnter black pieces (e.g., 'pawn d5'). Type 'done' to finish.")

    while True:
        if len(occupied) >= MAX_PIECES:
            print(f" Maximum limit of {MAX_PIECES} pieces reached. Automatically finishing input.")
            return black_pieces

        # Show current count to the user
        user_input = input(f"Black piece ({len(occupied)}/{MAX_PIECES} total): ").strip().lower()

        if user_input == "done":
            if not black_pieces:
                print("You must add at least one black piece.")
                continue
            return black_pieces

        parts = user_input.split()
        if len(parts) != 2:
            print(" Use format: piece square (e.g., 'pawn h6')")
            continue

        piece, square = parts
        # VALIDATION: Check piece type (must be pawn or rook)
        if piece not in VALID_PIECES:
            print(f" Invalid piece type '{piece}'. Must be one of: {', '.join(VALID_PIECES)}")
            continue
        # VALIDATION: Check square existence
        if square not in Board:
            print(" Invalid square. Try again.")
            continue
        # VALIDATION: Check square availability
        if square in occupied:
            print(" That square is already taken.")
            continue 

        black_pieces[square] = piece # stores the piece in both black_pieces and board
        occupied.add(square) # marks square as occupied
        Board[square] = piece
# 4. Main Program
def main():
    print("=== Chess Capture Checker ===")
    occupied = set()

    # Get white piece (1 piece added)
    white_piece, white_square = get_white_piece(occupied)

    # Get black pieces (Max of 15 remaining)
    black_pieces = get_black_pieces(occupied)

    # Find captures
    captures = find_captures(white_piece, white_square, black_pieces)

    # Show results
    print("\n--- Capture Results ---")
    if not captures:
        print(f"No black pieces can be captured by the {white_piece}.")
    else:
        print(f"The {white_piece} at {white_square.upper()} can capture:")
        for piece, square in captures:
            print(f" - {piece.capitalize()} at {square.upper()}")


if __name__ == "__main__":# Runs main() when the file is executed directly.
    main()

# ASSUMPTIONS BASED ON THE CODE LOGIC

# 1.  Board & Piece Assumptions
#     * Standard Chess Board: The code assumes a standard 8x8 grid (a1-h8).
#     * Piece Restriction: Only "pawn" and "rook" are considered valid piece types for *any* input (white or black), as enforced by the VALID_PIECES constant.
#     * Two-Sided Setup: The analysis involves exactly one white piece and one or more black pieces.
#     * Maximum Piece Count: The total number of pieces placed on the board (one white + all black pieces) will not exceed 16.

# 2.  Movement & Capture Assumptions
#     * White Perspective: All movement logic is calculated only for the white piece.
#     * Single-Step Capture: The primary goal is to determine if the white piece can make a single, immediate capture of any black piece.
#     * Pawn Direction and Attack: Pawns always move/attack forward (to a higher row number) and only attack diagonally (cannot move straight).
#     * Rook Blocking: The white rook stops its movement immediately upon reaching the first piece (the black piece) in a given line of sight. It does not check for blocking by friendly (white) pieces, assuming the input setup prevents this.
#     * No Movement Beyond Captures: The code does not calculate non-capturing moves (i.e., moving to an empty square). The focus is purely on squares where a black piece is present.

# 3.  Input Assumptions
#     * Case Insensitivity: User input for piece type and square is treated as lowercase.
#     * Input Format: Input must strictly follow the format: [piece_type] [square] (e.g., pawn d5).
#     * Single White Piece: The user will successfully enter one and only one white piece before being prompted for black pieces.
#     * Minimum Black Pieces: The user must enter at least one black piece to successfully exit the input loop (unless the 16-piece limit is reached first).

