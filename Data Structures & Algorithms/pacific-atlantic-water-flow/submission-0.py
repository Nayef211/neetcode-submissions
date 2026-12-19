class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """
        for a given cell can that cell go to pacific and to atlantic
        simple approach is to iterate through each cell and check pacific and atlantic for each one

        however this is not very efficient because of duplicated computations

        can we cache the results 
        each time we call pacific or atlantic, it marks another grid with its corresponding state
        for a dfs once we start to return from the call stack if pacific is true, then we update the state of the current cell to also be true for pacific

        ensures that we only hit each cell once

        states
        P - pacific
        A - atlantic
        B - both
        N - not visited
        """

        ROWS, COLS = len(heights), len(heights[0])
        pac = set()
        atl = set()


        def dfs(r, c, visited, prevHeight):
            if (
                (r,c) in visited or 
                not (0 <= r < ROWS) or
                not (0 <= c < COLS) or
                heights[r][c] < prevHeight 
            ):
                return

            visited.add((r, c))
            for (nextR, nextC) in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                dfs(nextR, nextC, visited, heights[r][c])
            

        # add rows and cols to their correct set
        for r in range(ROWS):
            # pac
            dfs(r, 0, pac, 0)
           
            # atl 
            dfs(r, COLS-1, atl, 0)

        for c in range(COLS):
           # pac
            dfs(0, c, pac, 0)
           
           # atl 
            dfs(ROWS-1, c, atl, 0)


        # format solution
        output = pac.intersection(atl)
        output = [list(coord) for coord in output]

        return output






