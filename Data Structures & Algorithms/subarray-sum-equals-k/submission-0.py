class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefixSum = 0
        hashmap = {0:1}

        for num in nums:
            prefixSum += num
            diff = prefixSum - k

            res += hashmap.get(diff, 0)
            hashmap[prefixSum] = 1 + hashmap.get(prefixSum, 0)
        return res

            
        return c