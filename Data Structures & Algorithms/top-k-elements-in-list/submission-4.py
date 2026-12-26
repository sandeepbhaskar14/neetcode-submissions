class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        freq = dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))

        res = []
        for key, val in freq.items():
            if k <= 0:
                return res
            res.append(key)
            k -= 1
        return res
            