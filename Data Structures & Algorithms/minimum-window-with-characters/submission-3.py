from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        2 pointer
        freqMap

        """
        if t == "":
            return ""
            
        freqS, freqT = defaultdict(int), defaultdict(int)
        for c in t:
            freqT[c] +=1

        l, r = 0, 0
        res = None
        resLen = float("inf")
        have, need = 0, len(freqT)

        while r < len(s):
            freqS[s[r]] += 1

            if freqS[s[r]] == freqT[s[r]]:
                have += 1
 
            while have == need:
                if r-l+1 < resLen:
                    resLen = r-l+1
                    res = (l, r)

                freqS[s[l]] -= 1
                if s[l] in freqT and freqS[s[l]] < freqT[s[l]]:
                    have-=1
                l+=1
            r += 1

        # print(res, resLen)
        if res:
            (l,r) = res
            return s[l:r+1]
        return "" 
