class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        maxLeft = []
        maxRight = []
        minLeftRight = []

        res = 0

        for i in range(len(height)):
            maxLeft.append(max(height[:i+1]))
        for i in range(len(height)-1, -1, -1):
            maxRight.insert(0, max(height[i:]))
        
        for max_ in range(len(height)):
            minLeftRight.append(min(maxLeft[max_], maxRight[max_]))

        for _ in range(len(height)):
            val = minLeftRight[_] - height[_]
            if val > 0:
                res += val

        return res
        