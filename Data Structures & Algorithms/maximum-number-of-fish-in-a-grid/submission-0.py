class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        ans = 0
        m, n = len(grid), len(grid[0])
        def dfs(i, j):
            curr = grid[i][j]
            grid[i][j] = 0
            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] != 0:
                    curr += dfs(ni, nj)
            return curr
        for i in range(m):
            for j in range(n):
                if grid[i][j] != 0:
                    temp = dfs(i, j)
                    if temp > ans:
                        ans = temp
        return ans
        
