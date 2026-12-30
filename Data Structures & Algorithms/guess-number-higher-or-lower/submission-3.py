# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        lo, hi = 1, n
        while lo <= hi:
            num = (lo + hi) // 2
            result = guess(num)
            # print(f"{num=},{result=}")
            if result == 0:
                return num
            elif result == 1:
                lo = num + 1
            else:
                hi = num - 1
        return lo
        
            