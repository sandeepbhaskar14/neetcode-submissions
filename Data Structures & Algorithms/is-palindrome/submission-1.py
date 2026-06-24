class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = ''
        for c in s:
            if c.isalpha():
                string += c.lower()
            elif c.isdigit():
                string += c
        return string == string[::-1]