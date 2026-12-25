from typing import List

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])

        # Collect all "O" cells on the border
        stack = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if (r in (0, rows-1) or c in (0, cols-1)) and board[r][c] == "O"
        ]

        # Mark every "O" connected to the border as safe
        while stack:
            r, c = stack.pop()
            if board[r][c] != "O":
                continue
            board[r][c] = "S"
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    stack.append((nr, nc))

        # Capture surrounded cells and restore safe ones
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"