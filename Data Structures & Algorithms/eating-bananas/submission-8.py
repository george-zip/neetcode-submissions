def eat_bananas(piles, k):
    hours = 0
    for p in piles:
        hours += -(-p // k)
    return hours

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo <= hi:
            k = (lo + hi) // 2
            hours = eat_bananas(piles, k)
            if hours > h:
                lo = k + 1
            else:
                hi = k - 1
        return lo