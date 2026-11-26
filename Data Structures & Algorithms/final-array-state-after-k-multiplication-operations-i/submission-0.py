class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        heap = [(num, idx) for idx, num in enumerate(nums)]
        heapq.heapify(heap)
        for _ in range(k):
            num, idx = heapq.heappop(heap)
            heapq.heappush(heap, (num*multiplier, idx))
        
        heap.sort(key= lambda x: x[1])
        return [num for num, idx in heap]