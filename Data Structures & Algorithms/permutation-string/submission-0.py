class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        string = sorted(s1)
        current = s2[:len(string)]
        if sorted(current) == string:
                return True

        for i in range(1, len(s2)-len(string)+1):
            current = current[1:] + s2[len(string)+i-1]
            if sorted(current) == string:
                return True

        return False
        