
class Solution:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.is_word = False

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        """
        create a trie with all words
        
        recursive algorithm with a visited grid
        mark cur as visited while dfs
        after dfs call mark it as unvisited

        iterate through each cell in the grid and use that as a starting point
        if the current node is a word, add the word to the output
        call dfs when one of the neighbors are the children of the current node
        """
        rows, cols = len(board), len(board[0])
        visited_grid = [[False for _ in range(cols)] for _ in range(rows)]
        output = set()

        # build trie
        root = self.TrieNode()
        for word in words:
            cur = root
            for c in word:
                if c not in cur.children:
                    cur.children[c] = self.TrieNode()
                cur = cur.children[c]
            cur.is_word = True

        def getValidNextCells(r, c):
            valid_cells = []

            for (r_incr, c_incr) in ((0, 1), (0,-1), (1, 0), (-1,0)):
                next_row = r + r_incr
                next_col = c + c_incr

                if 0 <= next_row < rows and 0 <= next_col < cols and not visited_grid[next_row][next_col]:
                    valid_cells.append((next_row, next_col))

            return valid_cells


        # iterate through trie
        def dfsHelper(cur, word, r, c):
            # print(word, r, c)
            # print(cur.children.keys())
            cur_char = board[r][c]
            
            if cur_char not in cur.children:
                return 
            
            cur = cur.children[cur_char]
            word += cur_char

            if cur.is_word:
                output.add(word)

            valid_cells = getValidNextCells(r, c)
            visited_grid[r][c] = True
            for (next_r, next_c) in valid_cells:
                dfsHelper(cur, word, next_r, next_c)
            visited_grid[r][c] = False

        # iterate through board
        for r in range(rows):
            for c in range(cols):
                dfsHelper(root, "", r, c)

        return list(output)