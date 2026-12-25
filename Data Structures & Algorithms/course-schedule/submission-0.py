from collections import deque
from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # [course, pre] means pre must be taken before course
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        # Start with courses that have no prerequisites
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0

        while queue:
            current = queue.popleft()
            taken += 1
            for nxt in graph[current]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        return taken == numCourses