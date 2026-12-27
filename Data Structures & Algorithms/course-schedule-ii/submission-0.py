from collections import deque
from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # [course, pre] means pre must be taken before course
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        # Start with courses that have no prerequisites
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        order = []

        while queue:
            current = queue.popleft()
            order.append(current)
            for nxt in graph[current]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        return order if len(order) == numCourses else []