"""
===============================================================================
LeetCode 36 — Valid Sudoku (Medium)
Pattern: HashSets (One-Pass 2D Grid Validation)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a partially filled 9x9 Sudoku board (a list of 9 rows, each holding
   9 strings: "1"-"9" or "." for empty), return True if the current board is
   valid, or False if it breaks any of Sudoku's three rules:

   1. No duplicate digits in any of the 9 rows.
   2. No duplicate digits in any of the 9 columns.
   3. No duplicate digits in any of the nine 3x3 sub-boxes.

   The catch: Empty cells (".") do NOT count as duplicates, and you do NOT
   need to solve the board—only check whether the currently placed digits
   break any rule.

   Real-world analogy:
   You're a referee glancing at a half-finished Sudoku puzzle on paper. You
   don't care how the player finishes it—you just check if they already
   accidentally wrote the same number twice in the same row, column, or 3x3 box.

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Checking every cell against every other cell in its row, column, and 3x3
     box repeats comparisons across the board.
   - Because Sudoku asks "have I seen this digit before?", using HashSets lets
     us check duplicates in O(1) time as we visit each cell exactly once.

3. THE THEORY / TOOL: defaultdict(set) + Integer Floor Division
   - `defaultdict(set)` automatically creates an empty set the first time we
     access a new key (no need for `if key not in dict:` boilerplate).
   - We maintain three dictionaries of sets:
     * `rows[r]`          -> digits seen in row `r` (0..8)
     * `cols[c]`          -> digits seen in column `c` (0..8)
     * `boxes[(r//3,c//3)]` -> digits seen in the 3x3 sub-box
   - The 3x3 box coordinate trick uses integer floor division (`// 3`):
     * rows/cols 0, 1, 2 -> 0
     * rows/cols 3, 4, 5 -> 1
     * rows/cols 6, 7, 8 -> 2
     So every cell inside the same 3x3 square maps to the same `(row_box, col_box)`
     tuple key.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create `rows`, `cols`, and `boxes` using `defaultdict(set)`.
   2. Loop `r` from `0` to `8`:
      - Loop `c` from `0` to `8`:
        - Grab `val = board[r][c]`.
        - If `val == "."`: `continue` (skip empty cells).
        - Compute `box_key = (r // 3, c // 3)`.
        - If `val in rows[r]` or `val in cols[c]` or `val in boxes[box_key]`:
          - Return `False`.
        - Add `val` to `rows[r]`, `cols[c]`, and `boxes[box_key]`.
   3. If both loops finish with no duplicates found, return `True`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(1)
            A standard Sudoku board is always fixed at 9x9 = 81 cells. Each
            cell does O(1) set lookups and insertions.
   - Space: O(1)
            At most 9 rows, 9 columns, and 9 boxes, each holding up to 9 digits.

6. WORKED TRACE: Detecting a duplicate "5" in the same 3x3 box
   Suppose board[0][1] = "5" and board[2][2] = "5":

   - At (r=0, c=1), val = "5":
     * box_key = (0 // 3, 1 // 3) = (0, 0)
     * Is "5" in rows[0], cols[1], or boxes[(0, 0)]? No.
     * Add "5" to rows[0], cols[1], boxes[(0, 0)].

   - At (r=2, c=2), val = "5":
     * box_key = (2 // 3, 2 // 3) = (0, 0)
     * Is "5" in rows[2]? No.
     * Is "5" in cols[2]? No.
     * Is "5" in boxes[(0, 0)]? YES! -> Immediately return False.

7. PYTHON PITFALLS TO AVOID
   - Passing key names into `defaultdict(r)` instead of the container type
     `defaultdict(set)`.
   - Writing `if val in rows[r] or cols[c] or boxes[box_key]:` (missing `val in`
     before `cols[c]` and `boxes[box_key]`). Python evaluates `or cols[c]` as
     "is this set non-empty?" instead of checking membership.
   - Indenting `.add(val)` lines inside the `if` block after `return False`
     (unreachable code) or indenting `return True` inside the loops (returns
     after checking only one cell).
   - Using `.append(val)` instead of `.add(val)` — lists use `.append()`, sets
     use `.add()`.
   - Checking for duplicates AFTER adding `val` to the sets (always triggers
     a false duplicate on the very first digit).

8. ONE-SENTENCE RULE TO REMEMBER
   "Track seen digits with three `defaultdict(set)` maps for rows, columns, and
    `(r // 3, c // 3)` 3x3 boxes—check before adding, and skip `.` cells."
===============================================================================
"""

from collections import defaultdict


def isValidSudoku(board):
    # To self-test: delete everything inside this function and rewrite from scratch.
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue

            box_key = (r // 3, c // 3)
            if val in rows[r] or val in cols[c] or val in boxes[box_key]:
                return False

            rows[r].add(val)
            cols[c].add(val)
            boxes[box_key].add(val)

    return True


if __name__ == "__main__":
    valid_board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    invalid_box_board = [
        ["8", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    test_cases = [
        ("Valid board", valid_board, True),
        ("Duplicate '8' in col 0 / box (0,0)", invalid_box_board, False),
    ]

    for name, board, expected in test_cases:
        result = isValidSudoku(board)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] {name} -> got {result}, expected {expected}")