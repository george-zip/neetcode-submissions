from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_counter = Counter(nums)
        reversed = defaultdict(list)
        for num, count in num_counter.items():
            reversed[count].append(num)
        result = []
        print(reversed)
        for i in range(len(nums), -1, -1):
            for num in reversed[i]:
                result.append(num)
                if len(result) == k:
                    return result
