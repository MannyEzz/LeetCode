class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        map = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for char in s:
            if char in map:
                if stack:
                    top = stack.pop()
                else:
                    return False
                if top != map[char]:
                    return False
            else:
                stack.append(char)
        return not stack