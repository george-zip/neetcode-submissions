class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = []
        for p, s in sorted(zip(position, speed), reverse=True, key=lambda x: x[0]):
            time = (target - p) / s
            if not fleet:
                fleet.append(time)
            elif time > fleet[-1]:
                fleet.append(time)
        return len(fleet)