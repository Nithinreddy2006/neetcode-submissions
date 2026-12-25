from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])

        def reachable(starts):
            visited = set(starts)
            stack = list(starts)

            while stack:
                r, c = stack.pop()
                for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                    if (0 <= nr < rows and 0 <= nc < cols
                            and (nr, nc) not in visited
                            and heights[nr][nc] >= heights[r][c]):
                        visited.add((nr, nc))
                        stack.append((nr, nc))

            return visited

        # Pacific touches the top and left edges
        pacific_starts = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]

        # Atlantic touches the bottom and right edges
        atlantic_starts = [(rows-1, c) for c in range(cols)] + [(r, cols-1) for r in range(rows)]

        both = reachable(pacific_starts) & reachable(atlantic_starts)

        return [[r, c] for r, c in both]