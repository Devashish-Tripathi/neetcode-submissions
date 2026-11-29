class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        ans = []
        for startA, endA in firstList:
            for startB, endB in secondList:
                if startB <= startA <= endB or startA <= startB <= endA:
                    ans.append([max(startA, startB), min(endA, endB)])
        return ans