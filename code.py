class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        if not grid:
            return 0
        cnt = 0

        def dfs(grid,i,j):
            if i>=0 and j>=0 and i<len(grid) and j<len(grid[0]):
                if grid[i][j] == "1":
                    grid[i][j]='#'
                    dfs(grid,i,j-1)
                    dfs(grid,i,j+1)
                    dfs(grid,i+1,j)
                    dfs(grid,i-1,j)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    dfs(grid,i,j)
                    cnt+=1
        
        return cnt
