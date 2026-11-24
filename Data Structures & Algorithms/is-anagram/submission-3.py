class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        pat = [0] * 26
        for c in s:
            pat[ord(c) - ord('a')] += 1
        for c in t:
            pat[ord(c) - ord('a')] -= 1
                
        for n in pat:
            if n != 0:
                return False
        return True