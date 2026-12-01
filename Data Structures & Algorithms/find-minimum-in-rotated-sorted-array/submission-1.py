class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo  = 0
        hi = len(nums)-1
        while hi  >= lo:
            k = (hi+lo)//2
            if nums[k] > nums[hi]:
                lo = k +1
            elif nums[k] < nums[lo]:
                hi = k
            else:
                return nums[lo]
