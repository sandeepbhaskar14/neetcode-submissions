class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        max_prefix = len(strs[0])

        for i in range(1, len(strs)):
            cnt = 0

            for j, char in enumerate(strs[i]):
                if j >= max_prefix or strs[0][j] != char:
                    break
                cnt += 1

            max_prefix = min(max_prefix, cnt)

        return strs[0][:max_prefix]