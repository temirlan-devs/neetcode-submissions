class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxarea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and h <= stack[-1][1]:
                index, height = stack.pop()
                maxarea = max(maxarea, (i - index) * height)
                start = index
            stack.append((start, h))

        while stack:
            index, height = stack.pop()
            maxarea = max(maxarea, (len(heights) - index) * height)
        
        return maxarea