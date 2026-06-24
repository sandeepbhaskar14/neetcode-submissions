class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = []
        left, right = 0, len(heights)-1
        
        while left < right:
            max_water  = min(heights[left], heights[right]) * (right-left)
            res.append(max_water)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return max(res)
