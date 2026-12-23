class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        i = 0
        stk = []
        for elem in pushed:
            stk.append(elem)
            while stk and i < len(popped) and stk[-1] == popped[i]:
                stk.pop()
                i += 1
        return not stk
            