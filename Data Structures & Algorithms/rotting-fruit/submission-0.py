from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        EMPTY = 0
        FRESH = 1
        ROTTEN = 2

        ROWS = len(grid)
        COLS = len(grid[0])

        def valid(i,j):
            return 0 <= i <= ROWS-1 and 0 <= j <= COLS-1

        queue = deque()
        for i in range(ROWS):
            for j in range(COLS):
                
                if grid[i][j] == ROTTEN:

                    queue.append([i,j])
        
        counter = 0
        length = len(queue)
        
        while queue:
            i,j = queue.popleft()
            length -= 1
            if length == -1:
                print(queue)
                length = len(queue)
                counter += 1
            

            for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:

                if valid(i+x,j+y) and grid[i+x][j+y] == FRESH:

                    queue.append([i+x,j+y])
                    grid[i+x][j+y] = ROTTEN
            

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == FRESH:
                    return -1
        
        return counter 

        


