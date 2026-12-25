class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            num = nums[mid]
            print(f"{lo=},{hi=},{mid=},{num=}")
            if mid > 0 and nums[mid - 1] > num:
                return num
            elif mid < n -1 and num > nums[mid + 1]:
                return nums[mid + 1]
            elif num > nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
        return nums[lo] if lo == 0 else nums[lo - 1]    