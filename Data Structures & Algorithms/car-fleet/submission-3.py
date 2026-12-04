class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos, sp in sorted(zip(position, speed), reverse=True, key=lambda x:x[0]):
            time = (target - pos) / sp
            # print(f"{pos=},{sp=}{time=}")
            if not stack:
                stack.append(time)
            elif time > stack[-1]:
                stack.append(time)
        return len(stack)