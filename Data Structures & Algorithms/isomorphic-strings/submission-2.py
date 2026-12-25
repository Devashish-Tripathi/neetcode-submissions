class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def func(s, t):
            mp = {}
            for i in range(len(s)):
                if s[i] in mp and t[i] != mp[s[i]]:
                    return False
                mp[s[i]] = t[i]
            return True
        return func(s, t) and func(t, s)