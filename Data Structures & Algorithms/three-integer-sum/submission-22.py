class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = set()
        n = len(nums)
        nums_sorted = sorted(nums)
        print(nums_sorted)
        for i in range(n - 2):
            j = i + 1
            k = n - 1
            while j < k:
                # print(f"{i=},{j=},{k=}")
                if nums_sorted[i] + nums_sorted[j] + nums_sorted[k] == 0:
                    answer.add(tuple([nums_sorted[i], nums_sorted[j], nums_sorted[k]]))
                    j += 1
                    k -= 1
                elif nums_sorted[j] + nums_sorted[k] > -nums_sorted[i]:
                    k -= 1
                else:
                    j += 1
        return list(answer)