class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        num_set = set(nums)
        longest_sequence = 1
        while num_set:
            num = num_set.pop()
            current_sequence_len = 1
            i = 1
            while num - i in num_set:
                num_set.remove(num - i)
                i += 1
                current_sequence_len += 1
            i = 1
            while num + i in num_set:
                num_set.remove(num + i)
                i += 1
                current_sequence_len += 1
            longest_sequence = max(longest_sequence, current_sequence_len)
        return longest_sequence