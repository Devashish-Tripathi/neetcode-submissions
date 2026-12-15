class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        if len(s) > 12:
            return []
        def func(i, dots, currIP):
            if dots == 4 and i == len(s):
                ans.append(currIP[:-1])
                return
            if dots > 4:
                return
            for j in range(i, min(i+3, len(s))):
                if i != j and s[i] == '0':
                    continue
                if int(s[i:j+1]) < 256:
                    func(j+1, dots+1, currIP + s[i:j+1]+'.')
        ans = []
        func(0, 0, "")
        return ans