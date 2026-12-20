def hours_to_eat(piles, rate):
    hours = 0
    for pile in piles:
        hours += -(-pile // rate)
    return hours

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo <= hi:
            k = (lo + hi) // 2
            hours = hours_to_eat(piles, k)
            if hours > h:
                lo = k + 1
            else:
                hi = k - 1
        return lo