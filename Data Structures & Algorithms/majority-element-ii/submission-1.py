class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        goal = len(nums)//3
        res = []
        hashmap = {}

        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)
            if hashmap[num] > goal and num not in res:
                res.append(num)
        return res
