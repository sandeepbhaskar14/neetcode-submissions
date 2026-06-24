class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        new_word = ''
        j, k = 0, 0

        while j < len(word1) and k < len(word2):
            new_word += word1[j]
            new_word += word2[k]
            j, k = j + 1, k + 1
        
        while j < len(word1):
            new_word += word1[j]
            j += 1

        while k < len(word2):
            new_word += word2[k]
            k += 1
        return new_word