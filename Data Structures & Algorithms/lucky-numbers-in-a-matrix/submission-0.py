class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        ans = []
        m, n = len(matrix), len(matrix[0])
        for i in range(m):
            mini = min(matrix[i])
            idx = matrix[i].index(mini)
            if mini == max([matrix[r][idx] for r in range(m)]):
                ans.append(mini)
        return ans
