from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        kahns algo indegrees == 0
        verify node count == visited count
        """
        if len(prerequisites) == 0:
            return True

        courseGraph = [[] for _ in range(numCourses)]
        inDegrees = [0 for _ in range(numCourses)]

        for cur, prereq in prerequisites:
            courseGraph[prereq].append(cur)

            inDegrees[cur] += 1
        

        completedCourses = 0
        q = deque()
        for course, inDegree in enumerate(inDegrees):
            if inDegree == 0:
                q.append(course)


        # print(q)
        while q:
            cur = q.popleft()
            for nextCourse in courseGraph[cur]:
                inDegrees[nextCourse] -= 1
                if inDegrees[nextCourse] == 0:
                    q.append(nextCourse)
            completedCourses +=1

        return completedCourses == numCourses