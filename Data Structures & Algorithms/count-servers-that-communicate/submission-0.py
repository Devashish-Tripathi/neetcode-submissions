class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                found = False
                for col in range(n):
                    if col != j and grid[i][col] == 1:
                        found = True
                        break
                if not found:
                    for row in range(m):
                        if row != i and grid[row][j] == 1:
                            found = True
                            break
                if found:
                    ans += 1
        return ans