class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = set()
        nums_sorted = sorted(nums)
        n = len(nums_sorted)
        # print(nums_sorted)
        for i in range(n - 2):
            j = i + 1 
            k = n - 1
            while j < k:
                val = nums_sorted[i] + nums_sorted[j] + nums_sorted[k]
                # print(i, j, k, nums_sorted[i], nums_sorted[j], nums_sorted[k])
                if val == 0:
                    answer.add(
                        tuple(sorted([nums_sorted[i], nums_sorted[j], nums_sorted[k]]))
                    )
                    k -= 1
                    j += 1
                elif nums_sorted[j] + nums_sorted[k] > -nums_sorted[i]:
                    k -= 1
                else:
                    j += 1
        return list(answer)