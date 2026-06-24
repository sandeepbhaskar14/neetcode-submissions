class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]

        elif len(strs) > 1:
            strs = '/'.join(strs)
        elif strs == []:
            return '-'
        else: # strs = [""]
            strs = ''
        return strs


    def decode(self, s: str) -> List[str]:
        if '/' in s:
            s = s.split('/')
            return s
        elif s == '':
            return [""]
        elif s == '-':
            return []
        return [s]