class Solution:
    def trap(self, height: List[int]) -> int:
        # res = 0
        # leftElevation = [0] * len(height)
        # rightElevation = [0] * len(height)

        # # right elevation
        # rightMax = 0
        # for i in range(len(height)-1, -1,-1):
        #     rightMax = max(rightMax, height[i])
        #     rightElevation[i] = rightMax

        
        # # left elevation
        # leftMax = 0
        # for i in range(len(height)):
        #     leftMax = max(leftMax, height[i])
        #     curWater = min(rightElevation[i], leftMax) - height[i]
        #     res += curWater

        # return res

        res = 0
        l, r = 0, len(height)-1
        leftMax, rightMax = height[l], height[r]
        
        while l<r:
            if leftMax < rightMax:
                l+=1
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]
            else:
                r-=1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res

