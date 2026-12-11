class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = nums[mid]
            if mid > 0 and val < nums[mid - 1]:
                return val
            elif mid < n - 1 and val > nums[mid + 1]:
                return nums[mid + 1]
            elif val > nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
        return nums[lo]