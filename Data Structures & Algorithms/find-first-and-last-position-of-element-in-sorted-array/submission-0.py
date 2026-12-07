class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def binarySearch(x):
            left, right = 0, len(nums)
            while left < right:
                mid = left+(right-left)//2
                if nums[mid] >= x:
                    right = mid
                else:
                    left = mid+1
            return left
        start = binarySearch(target)
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        return [start, binarySearch(target+1)-1]