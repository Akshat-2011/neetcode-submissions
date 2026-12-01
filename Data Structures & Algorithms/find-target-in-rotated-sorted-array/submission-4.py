class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums) -1 
        while hi >=lo:
            k = (lo+hi)//2
            if nums[k] == target:
                return k
            if  nums[k] > nums[hi]:
                if  nums[lo] <= target <= nums[k-1]:
                    hi = k -1
                else:
                    lo = k +1
            else:
                if k + 1 >= len(nums):
                    break
                if nums[k+1]  <= target  <= nums[hi]:
                    lo  = k +1
                else:
                    hi = k - 1

        return -1
        