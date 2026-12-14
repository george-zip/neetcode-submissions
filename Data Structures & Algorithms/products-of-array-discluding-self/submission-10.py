class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        for i in range(n - 2, -1, -1):
            output[i] = nums[i + 1] * output[i + 1]
        # print(f"{output=}")
        prefix = nums[0]
        for i in range(1, n):
            output[i] *= prefix
            prefix *= nums[i]
        return output