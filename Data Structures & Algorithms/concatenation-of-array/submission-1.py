class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [1] * (len(nums)*2)
        j = 0
        for i in range(len(ans)):
            if i == len(nums):
                j = 0
            ans[i] = nums[j]
            j += 1
        return ans