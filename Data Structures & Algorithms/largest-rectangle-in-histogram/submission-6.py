class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largest_rectangle = 0
        for idx, height in enumerate(heights):
            start = idx
            while stack and height < stack[-1][1]:
                start, old_height = stack.pop()
                largest_rectangle = max(
                    largest_rectangle,
                    (idx - start) * old_height
                )
            stack.append((start, height))
        for start, height in stack:
            largest_rectangle = max(
                largest_rectangle,
                (len(heights) - start) * height
            )
        return largest_rectangle
