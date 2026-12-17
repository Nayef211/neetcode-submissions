class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = [[False for _ in range(COLS)] for _ in range(ROWS)]

        def getNextCells(r, c):
            nextCells = []
            for rIncr, cIncr in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nextR = r + rIncr
                nextC = c + cIncr
                
                if 0 <= nextR < ROWS and 0 <= nextC < COLS and not visited[nextR][nextC]:
                    nextCells.append((nextR, nextC))

            return nextCells


        def dfsHelper(curIdx, r, c):
            
            curChar = board[r][c]
            if curChar != word[curIdx]:
                return False
            
            if curIdx == len(word)-1:
                return True
            
            foundWord = False
            
            visited[r][c] = True
            for nextR, nextC in getNextCells(r,c):
                foundWord = foundWord or dfsHelper(curIdx +1, nextR, nextC)
            visited[r][c] = False

            return foundWord
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfsHelper(0, r, c):
                    return True

        return False