from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                # skip duplicates at the same depth
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                # sorted, so all later values are too big as well
                if candidates[i] > remaining:
                    break

                path.append(candidates[i])
                backtrack(i + 1, remaining - candidates[i])  # use each element once
                path.pop()

        backtrack(0, target)
        return result