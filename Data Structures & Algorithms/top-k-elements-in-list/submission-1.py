class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        nums.sort()
        result = []

        for i, num in enumerate(set(nums)):
            hash_map[num] = nums.count(num)

        sorted_hashmap = sorted(hash_map.items(), key=lambda item: item[1], reverse=True)

        v = sorted_hashmap[:k]
        for num, count in v:
            result.append(num)

        return result
        
