from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = Counter(nums)
        result = []

        sorted_hashmap = sorted(hash_map.items(), key=lambda item: item[1], reverse=True)

        v = sorted_hashmap[:k]
        for num, count in v:
            result.append(num)

        return result
        
