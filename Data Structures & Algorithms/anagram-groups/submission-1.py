from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = defaultdict(list)

        for s in strs:
            pattern = [0] * 26
            for i, c in enumerate(s):
                pattern[ord(c) - ord('a')] += 1
            freq[tuple(pattern)].append(s)
        return list(freq.values())