from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        longest = 1
        max_character_count = 0
        s_count = Counter()
        left = 0
        for right, char in enumerate(s):
            s_count[char] += 1
            if s_count[char] > max_character_count:
                max_character_count = s_count[char]
            # print(f"{left=},{right=},{max_character_count=},{s_count=}")
            while (right - left + 1) - max_character_count > k:
                char = s[left]
                s_count[char] -= 1
                left += 1
            longest = max(
                longest,
                right - left + 1
            )
        return longest