class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for i, num in enumerate(nums):
            rest = target - num
            if rest in hash_map:
                return [hash_map[rest], i]
            else:
                hash_map[num] = i
        