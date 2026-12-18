from collections import Counter

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        max_substring = 0
        left = 0
        char_count = Counter()
        for right, char in enumerate(s):
            char_count[char] += 1
            while char_count[char] > 1:
                c2 = s[left]
                char_count[c2] -= 1
                left += 1
            # print(f"{s[left:right + 1]},{right=},{left=}")
            max_substring = max(max_substring, right - left + 1)
        return max_substring