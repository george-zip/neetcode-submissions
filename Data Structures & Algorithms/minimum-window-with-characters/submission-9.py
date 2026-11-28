from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        min_substring = ""
        t_count = Counter(t)
        s_count = Counter()
        left = 0
        need = len(t_count)
        for right, c in enumerate(s):
            s_count[c] += 1
            if c in t_count and s_count[c] == t_count[c]:
                need -=1 
            while need == 0:
                # print(s[left:right+1])
                if not min_substring or len(min_substring) > right - left + 1:
                    min_substring = s[left:right+1]
                c = s[left]
                s_count[c] -= 1
                if c in t_count and s_count[c] < t_count[c]:
                    need += 1
                left += 1
        return min_substring