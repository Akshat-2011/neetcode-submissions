import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        lo = 0
        hi = m-1
        while hi >= lo:
            mid = (hi+lo)//2
            mid_row = matrix[mid]
            if min(mid_row) <= target <= max(mid_row):
                index = bisect.bisect_left(mid_row, target)
                if index < len(mid_row) and mid_row[index] == target:
                    return True
                return False
            elif target > min(mid_row):
                lo = mid + 1
            else:
                hi = mid -1
        return False


