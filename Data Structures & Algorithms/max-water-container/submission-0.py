class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largestarea = 0
        left = 0
        right = len(heights) -1

        while left < right:
            width = right - left
            hieght = min(heights[left], heights[right])
            currentarea = width * hieght
            largestarea = max(largestarea, currentarea)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return largestarea