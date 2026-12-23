class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        stack = []
        maxArea = 0

        for i, h in enumerate(heights):
            
            start = i
            while stack and h <= stack[-1][1]:
                ind, height = stack.pop()
                area = (i - ind) * height
                maxArea = max(area, maxArea)
                start = ind
                

            stack.append((start, h))

        while stack:
            ind, height = stack.pop()
            area = (len(heights) - ind) * height
            maxArea = max(area, maxArea)

        return maxArea

        
