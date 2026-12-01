class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_rectangle = 0
        rectangles = []
        for idx, height in enumerate(heights):
            start = idx
            while rectangles and height < rectangles[-1][1]:
                start, prev_height = rectangles.pop()
                max_rectangle = max(
                    max_rectangle,
                    (idx - start) * prev_height
                )
            rectangles.append((start, height))
        for start, height in rectangles:
            max_rectangle = max(
                max_rectangle,
                (len(heights) - start) * height
            )
        return max_rectangle