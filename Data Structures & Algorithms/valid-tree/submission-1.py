from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False

        adjList = [[] for _ in range(n)]

        for n1, n2 in edges:
            adjList[n1].append(n2)
            adjList[n2].append(n1)

        q = deque([(0,-1)])
        visited = set()
        visitedNodeCount = 0
        while q:
            cur, parent = q.popleft()
            visited.add(cur)
            visitedNodeCount +=1

            for nxt in adjList[cur]:
                if nxt != parent: 
                    if nxt in visited:
                        return False
                    q.append((nxt, cur))

        return visitedNodeCount == n
        