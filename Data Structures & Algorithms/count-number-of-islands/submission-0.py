class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(i,j):

            if grid[i][j] == '0':
                return 0
            
            elif grid[i][j] == 'X':
                return 0 
            

            grid[i][j] = 'X'

            if i > 0:
                dfs(i-1,j)
            
            if i < ROWS-1:
                dfs(i+1,j)
            
            if j>0:
                dfs(i,j-1)
            
            if j < COLS-1:
                dfs(i,j+1)
            


            return 1 
        

        num = 0
        for i in range(ROWS):
            for j in range(COLS):

                    num += dfs(i,j)
        

        return num



            




