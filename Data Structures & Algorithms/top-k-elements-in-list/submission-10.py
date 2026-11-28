from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = Counter(nums)
        nums_by_frequency = defaultdict(list)
        for num, freq in frequencies.items():
            nums_by_frequency[freq].append(num)
        answer = []
        for i in range(len(nums), 0, -1):
            for num in nums_by_frequency[i]:
                answer.append(num)
                if len(answer) >= k:
                    return answer
        return answer