from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        if n == 1:
            return 1
        longest_substring = 0
        s_counter = Counter()
        most_frequent = 0
        left = 0
        for right, char in enumerate(s):
            s_counter[char] += 1
            most_frequent = max(most_frequent, s_counter[char])
            while (right - left + 1) - most_frequent > k:
                char = s[left]
                s_counter[char] -= 1
                left += 1
            # print(s[left:right+1])
            longest_substring = max(longest_substring, right - left + 1)
        return longest_substring