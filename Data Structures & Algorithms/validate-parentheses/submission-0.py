class Solution:
    def isValid(self, s: str) -> bool:
        """
        stack pushes left parentheses
        map right parentheses to left
        when encountering right parentheses pop from stack
        """
        parentheses_map = {
            "}":"{", 
            "]":"[", 
            ")":"(", 
            }
        stack = list()

        for c in s:
            if c in ("{", "[", "("):
                stack.append(c)
            elif len(stack) == 0 or parentheses_map[c] != stack.pop():
                return False

        return len(stack) == 0