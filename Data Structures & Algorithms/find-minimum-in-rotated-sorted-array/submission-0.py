class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        binary search
        l, r
        while l < r:
        if mid > l : rotation is to the right so set l = mid + 1
        if mid < l : rotation is to the left so set r = mid - 1
        

        at the end 

        3,4,5,6,1,2

        l = 0 
        r = 5 
        mid = l+(l+r)//2 = 2

        l=3
        r = 5
        mid = 3+1 = 4

        l = 3
        r = 3


        return min of l and r
        """

        l = 0
        r = len(nums) - 1
        res = nums[0]

        
        while l < r:
            mid = l+(r-l)//2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid 


        return nums[l]