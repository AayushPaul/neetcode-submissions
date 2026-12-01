class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #U: If a fresh fruit is horizontally or vertically adjacent to rotten fruit, 
        # then fresh fruit also becomes rotten. 

            # Return min number of minutes that must elapse until there are zero fresh fruits. 
            # If state is impossible with grid, return -1. 

            # Every minute, if fresh fruit is horizontally or vertically adjacent to rotten fruit, 
            # then fresh fruit also becomes rotten. 

        #M/P: BFS
            # variable to keep track of fresh oranges (there must be 0 fresh fruits remaining at the end)

        #I: 
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque() 
        fresh = 0 
        time = 0 

        for row in range(ROWS): 
            for col in range(COLS): 
                if grid[row][col] == 1: 
                    fresh += 1

                if grid[row][col] == 2: 
                    queue.append((row, col)) 
        
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

        while fresh > 0 and queue: 
            for _ in range(len(queue)):
                row, col = queue.popleft() 

                for dr, dc in directions: 
                    if row + dr < 0 or row + dr >= ROWS or col + dc < 0 or col + dc >= COLS or grid[row + dr][col + dc] != 1: 
                            continue 
                    
                    grid[row + dr][col + dc] = 2
                    queue.append((row + dr, col + dc))
                    fresh -= 1

            time += 1
        
        return time if fresh == 0 else -1 # returns -1 when queue is empty, but fresh is still > 0

        #R: 
            # grid = [[1, 1, 0], 
            #        [[0, 1, 1], 
            #        [[0, 1, 2]]

            # Iterate through the grid and count the #1's (fresh oranges) 
            # 5 1's 

            # Four possible directions for algorithm to go through 
                # up, down, left, right
            
            # queue = ((2, 2))
            # row, col = 2, 2
        
        #E: Time: O(n^2*n), Space: O(n^2) 
