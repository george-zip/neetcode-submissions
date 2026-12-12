from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_counter = Counter(s1)
        s2_counter = Counter()
        left = 0
        for right, char in enumerate(s2):
            s2_counter[char] += 1
            if right - left + 1 == len(s1):
                if s1_counter == s2_counter:
                    return True
                char = s2[left]
                s2_counter[char] -= 1
                left += 1
        return False