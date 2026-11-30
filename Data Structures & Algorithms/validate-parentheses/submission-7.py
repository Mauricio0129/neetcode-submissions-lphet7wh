class Solution:
    def isValid(self, s: str) -> bool:
        closers = {
            ")": "(",
            "}": "{",
            "]": "[",
        }

        stack = []

        for char in s:
            if char not in closers:
                stack.append(char)
                continue

            looking_for = closers[char]

            if not stack or stack[-1] != looking_for:
                return False
            
            stack.pop()
        
        return False if stack else True 
            
            
