class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        maxFreq = 0
        l = r = 0
        charCount = {}

        while r < len(s):
            curCount = charCount.get(s[r], 0) + 1
            charCount[s[r]] = curCount
            maxFreq = max(curCount, maxFreq)

            while r - l + 1 - maxFreq > k:
                charCount[s[l]] -=1
                l+=1


            res = max(res, r-l+1)
            r+=1
        
        return res
