class Solution:
    def search(self, nums: List[int], target: int) -> int:
        result = -1
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            num = nums[mid]
            print(f"{lo=},{hi=},{mid=},{num=}")
            if num == target:
                result = mid
                break
            elif nums[lo] <= num:
                # left side sorted
                if nums[lo] <= target < num:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                # right side sorted
                if num < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1 
        return result