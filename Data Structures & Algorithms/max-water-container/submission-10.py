class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left, right = 0 , len(heights) -1
        max_water = 0
        
        while left < right:
            distance = right - left
            smallest = min(heights[left], heights[right])

            current = distance * smallest
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
            max_water = max(max_water, current)
        return max_water
         