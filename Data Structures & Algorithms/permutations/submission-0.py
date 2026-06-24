class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def swap(nums, i, j):
            nums[i], nums[j] = nums[j], nums[i]

        def solve(nums, index, ans):
            # base case
            if index >= len(nums):
                ans.append(nums[:])
                return
            
            for i in range(index, len(nums)):
                swap(nums, i, index)
                solve(nums, index+1, ans)

                # backtrack
                swap(nums, i, index)
        
        ans = []
        solve(nums, 0, ans)
        return ans