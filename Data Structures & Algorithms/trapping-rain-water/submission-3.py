class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        left_max, right_max = height[0], height[-1]
        total_water = 0

        while left <= right:

            if left_max <= right_max:
                left_max = max(left_max, height[left])
                total_water += left_max - height[left]
                left += 1
            
            else:
                right_max = max(right_max, height[right])
                total_water += right_max - height[right]
                right -= 1
            
        return total_water