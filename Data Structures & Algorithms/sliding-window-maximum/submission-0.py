class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        if not nums:
            return result
            
        current = nums[:k]
        result.append(max(current))

        for i in range(1, len(nums) - k + 1):
            current = current[1:] + [nums[k + i - 1]]
            result.append(max(current))

        return result