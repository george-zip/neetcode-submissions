class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = []
        for p, s in sorted(zip(position, speed), key=lambda x: x[0], reverse=True):
            time = (target - p) / s
            if not fleet or time > fleet[-1]:
                fleet.append(time)
        return len(fleet)