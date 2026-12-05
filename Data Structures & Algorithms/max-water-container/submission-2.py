class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        container = 0

        while left < right :
            top = min(heights[right], heights[left])
            width = right - left
            if (width * top) > container :
                container = width * top
            
            if heights[left] >= heights[right] :
                right -= 1
            else :
                left += 1
        
        return container
