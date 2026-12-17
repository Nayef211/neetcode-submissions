class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        1 1 2 8
        48 24 6 1
        """
        # leftProd = [1] * len(nums)
        # rightProd = [1] * len(nums)
        # soln = [1] * len(nums)

        # for i in range(len(nums)-2, -1, -1):
        #     leftProd[i] = leftProd[i+1] * nums[i+1]

        # for i in range(1, len(nums)):
        #     rightProd[i] = rightProd[i-1] * nums[i-1]

        # for i in range(len(nums)):
        #     soln[i] = leftProd[i] * rightProd[i]

        # return soln
        res = [1] * len(nums)
        
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res
