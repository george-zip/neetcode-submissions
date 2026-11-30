from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        s_count = Counter()
        most_frequent = 0
        longest_substring = 0
        left = 0
        for right, c in enumerate(s):
            s_count[c] += 1
            most_frequent = max(
                most_frequent,
                s_count[c]
            )
            while (right - left + 1) - most_frequent > k:
                c = s[left]
                s_count[c] -= 1
                left += 1
            longest_substring = max(
                longest_substring,
                right - left + 1
            )
        return longest_substring