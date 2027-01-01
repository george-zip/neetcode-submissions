from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        result = ""
        t_count = Counter(t)
        s_count = Counter()
        need = len(t_count)
        left = 0
        for right, char in enumerate(s):
            # print(f"{right=},{char=},{left=}")
            s_count[char] += 1
            if char in t_count and s_count[char] == t_count[char]:
                need -= 1
                while need == 0:
                    # print(f"{need=},{left=}")
                    if not result or len(result) > right - left + 1:
                        result = s[left : right + 1]
                    char = s[left]
                    s_count[char] -= 1
                    left += 1
                    if char in t_count and s_count[char] < t_count[char]:
                        need += 1
            # print(f"{s_count=},{t_count=}")
        return result
