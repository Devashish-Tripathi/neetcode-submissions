class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k >= len(num):
            return "0"
        num = list(num)
        l = 0
        for r in range(len(num)):
            while l > 0 and k > 0 and num[l-1] > num[r]:
                l -= 1
                k -= 1
            num[l] = num[r]
            l += 1
        
        l -= k
        i = 0
        while i < l and num[i] == '0':
            i += 1
        ans = ''.join(num[i:l])
        return ans if ans else '0'
         
