"""Edit distance (ADM §10.2)."""

import math


def edit_distance(s: str, t: str) -> int:
    """Return the fewest single-character edits that turn s into t.

    Insert, delete and substitute each cost 1.
    """
    
    rows, cols = len(s), len(t)
    board = [[math.inf for _ in range(cols + 1)] for _ in range(rows + 1)]

    # row = string 1

    # s = act

    for i in range(len(s) + 1):
        board[i][0] = i

    for j in range(len(t) + 1):
        board[0][j] = j

    # assumptions: the dp indexes are 1 indexed, because 0 is saved for the empty string
    for i in range(rows):
        for j in range(cols):
            if s[i] == t[j]:
                board[i+1][j+1] = board[i][j]
            else:
                # substitution:
                # we assume that s[:i] and s[:j] are the same, so we can just swap one character

                board[i+1][j+1] = min(board[i][j], board[i+1][j], board[i][j+1]) + 1
                # insertion
                # a -> ac
                # dp[i][j] = dp[i][j-1] + 1

                # deletion
                # ac -> a
                # dp[i][j] = dp[i-1][j] + 1
    # col = string 2

    # for r in board:
    #     print(r)
    return board[rows][cols]

def main():
    edit_distance("act", "cat")
    edit_distance("act", "catt")


if __name__ == "__main__":
    main()
