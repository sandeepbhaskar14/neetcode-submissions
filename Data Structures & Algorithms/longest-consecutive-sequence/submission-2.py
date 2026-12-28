class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        res = 0
        for num in nums_set:
            cnt = 0
            if num-1 not in nums_set:
                while num in nums_set:
                    cnt += 1
                    num += 1
                res = max(res, cnt)
        return res