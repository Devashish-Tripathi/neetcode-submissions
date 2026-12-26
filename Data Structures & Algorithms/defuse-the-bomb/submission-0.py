class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        if k == 0:
            return [0] * n
        ans = [0] * n
        for i in range(n):
            if k > 0:
                for j in range(1, k+1):
                    ans[i] += code[(i+j)%n]
            else:
                for j in range(1, -k+1):
                    ans[i] += code[(i-j+n)%n]
        return ans