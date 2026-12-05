from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        min_str = ""
        t_count = Counter(t)
        need = len(t_count)
        s_count = Counter()
        left = 0
        # print(f"{t_count=}")
        for right, char in enumerate(s):
            s_count[char] += 1
            if char in t_count and s_count[char] == t_count[char]:
                need -= 1
            # print(f"{right=},{char=},{left=}{need=},{s_count=}")
            while need == 0:
                if not min_str or len(min_str) > right - left + 1:
                    min_str = s[left:right+1]
                char = s[left]
                s_count[char] -= 1
                if char in t_count and s_count[char] < t_count[char]:
                    need += 1
                left += 1
                # print(f"{min_str=}")
        return min_str