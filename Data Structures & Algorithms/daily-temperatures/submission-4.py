class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        stack = []
        for idx, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                _, prev_idx = stack.pop()
                answer[prev_idx] = idx - prev_idx
            stack.append((temp, idx))
        return answer