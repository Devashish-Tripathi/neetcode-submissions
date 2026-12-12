class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        countW = blocks[:k].count("W")
        ans = countW
        for right in range(k, n):
            if blocks[right-k] == 'W':
                countW -= 1
            if blocks[right] == 'W':
                countW += 1
            ans = min(ans, countW)
        return ans