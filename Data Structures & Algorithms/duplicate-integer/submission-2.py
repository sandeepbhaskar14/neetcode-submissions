class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_set = {}
        for num in nums:
            hash_set[num] = hash_set.get(num, 0) + 1
            if hash_set[num] > 1:
                return True
        return False
