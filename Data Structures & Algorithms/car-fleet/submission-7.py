class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos, sp in sorted(zip(position, speed), reverse=True, key=lambda p:p[0]):
            eta = (target - pos) / sp
            # print(f"{pos=},{sp=},{eta=},{stack=}")
            if not stack or eta > stack[-1]:
                stack.append(eta)
        return len(stack)