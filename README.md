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

