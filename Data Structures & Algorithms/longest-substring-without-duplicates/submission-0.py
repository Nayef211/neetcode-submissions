class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        - go through the string using 2 pointers and create a counter that tracks the number of times a character was found
        - whenever we have the same character repeating, we advance left pointer until the character's frequency drops to 1 and then continue advancing right pointer
        - update longest length each time we have a repetition
        """
        charFreq = defaultdict(int)
        
        if len(s)<=1:
            return len(s)

        longestLen = 0
        l, r = 0, 1
        charFreq[s[l]] += 1

        while r < len(s):
            charFreq[s[r]] += 1
            if charFreq[s[r]] > 1:
                longestLen = max(longestLen, r-l)

                while charFreq[s[r]] > 1:
                    charFreq[s[l]] -= 1
                    l+=1
            r+=1


        return max(longestLen, r-l)