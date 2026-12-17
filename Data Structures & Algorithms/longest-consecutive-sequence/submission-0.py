class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        create a set 
        iterate through the set from the start of a seq, remove from hashset when       procesing
        """
        longest = 0
        numSet = set(nums)
        while len(numSet) > 0:
            curLongest = 0
            cur = next(iter(numSet))
            while cur - 1 in numSet:
                cur -= 1
            
            while cur in numSet:
                numSet.remove(cur)
                cur += 1
                curLongest +=1

            longest = max(longest, curLongest)

        return longest
