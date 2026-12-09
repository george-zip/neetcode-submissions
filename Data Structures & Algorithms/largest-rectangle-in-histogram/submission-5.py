class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largest_rectangle = 0
        for idx, height in enumerate(heights):
            start = idx
            while stack and height < stack[-1][0]:
                h, start = stack.pop()
                largest_rectangle = max(
                    largest_rectangle,
                    (idx - start) * h
                )
            stack.append((height, start))
        n = len(heights)
        for height, start in stack:
            largest_rectangle = max(
                largest_rectangle,
                (n - start) * height
            )
        return largest_rectangle
