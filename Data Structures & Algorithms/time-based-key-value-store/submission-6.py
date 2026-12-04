class TimeMap:

    def __init__(self):
        self.cache = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.cache:
            return ""
        time_series = self.cache[key]
        lo, hi = 0, len(time_series) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            ts, val = time_series[mid]
            if ts == timestamp:
                return val
            elif ts > timestamp:
                hi = mid - 1
            else:
                lo = mid + 1
        return time_series[lo - 1][1] if lo > 0 else ""
        
