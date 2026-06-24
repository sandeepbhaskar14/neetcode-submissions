class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # longest = 0

        # for i in range(len(s)):
        #     char_set = set()
        #     for j in range(i, len(s)):
        #         if s[j] in char_set:
        #             break
        #         char_set.add(s[j])
        #     longest = max(longest, len(char_set))
        
        # return longest

        # ------- sliding window echnique -----------------
        hash_set = set()
        longest = 0
        left = 0
        for i in range(len(s)):      
            while s[i] in hash_set:
                hash_set.remove(s[left])
                left += 1
            hash_set.add(s[i])
            longest = max(longest, len(hash_set))
        return longest
            