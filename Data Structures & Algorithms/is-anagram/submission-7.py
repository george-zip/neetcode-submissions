from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_count = Counter(s)
        for c in t:
            letter_count[c] -= 1
        return all(
            val == 0 for val in letter_count.values()
        )