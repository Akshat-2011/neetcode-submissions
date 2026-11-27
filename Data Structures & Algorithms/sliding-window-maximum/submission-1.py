import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        res = []
        for r, x in enumerate(nums):
            heapq.heappush(heap, (-x, r))      # min-heap, so negate
            if r >= k - 1:
                while heap[0][1] <= r - k:     # top is outside the window
                    heapq.heappop(heap)
                res.append(-heap[0][0])
        return res
        