def eat_bananas(piles, k) -> int:
    hours = 0
    for pile in piles:
        hours += -(-pile // k)
    return hours

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo <= hi:
            rate = (lo + hi) // 2
            print(rate)
            hours = eat_bananas(piles, rate)
            if hours > h:
                lo = rate + 1
            else:
                hi = rate - 1
        return lo