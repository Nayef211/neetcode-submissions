class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output = []
        
        # sort nums so we can break early
        nums = sorted(nums)

        def backtrack(curSum, curIdx, curPath):
            if curSum == target:
                output.append(curPath[:])
                return
            
            # if curSum > target or curIdx >= len(nums):
            #     return

            # curPath.append(nums[curIdx])
            # backtrack(curSum + nums[curIdx], curIdx, curPath)
            # curPath.pop()
            # backtrack(curSum, curIdx+1, curPath)
                

            for i in range(curIdx, len(nums)):
                if curSum + nums[i] > target:
                    return
                
                curPath.append(nums[i])
                backtrack(curSum + nums[i], i, curPath)
                curPath.pop()


        backtrack(0, 0, [])
        return output