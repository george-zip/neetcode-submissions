class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        lo, hi = 0, len(s) - 1
        while lo < hi:
            # print(f"{lo=},{hi=},{s[lo]=},{s[hi]=}")
            if not s[lo].isalnum():
                lo += 1
            elif not s[hi].isalnum():
                hi -= 1
            elif s[lo] != s[hi]:
                return False
            else:
                lo += 1
                hi -= 1
        return True