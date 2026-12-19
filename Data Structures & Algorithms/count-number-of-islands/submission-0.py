class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfsHelper(r, c):
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or grid[r][c] != "1" or visitedGrid[r][c]:
                return
            
            visitedGrid[r][c] = True

            for r_incr, c_incr in ((0,1), (0, -1), (1, 0), (-1, 0)):
                dfsHelper(r + r_incr, c + c_incr)


        islandCount = 0
        ROWS, COLS = len(grid), len(grid[0])
        visitedGrid = [[False for _ in range(COLS)] for _ in range(ROWS)]


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and not visitedGrid[r][c]:
                    islandCount += 1
                    dfsHelper(r, c)

        return islandCount
        
