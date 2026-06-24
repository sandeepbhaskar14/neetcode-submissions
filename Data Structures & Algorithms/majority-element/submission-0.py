class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash_map = {}
        longest = 0
        for i in set(nums):
            count = nums.count(i)
            hash_map[count] = i
            longest = max(longest, count)
        return hash_map[longest]