class Solution:
    def isValid(self, s: str) -> bool:
        paranthesis = {
            '(': ')',
            '[': ']',
            '{': '}'
        }

        stack = []
        for ch in s:
            if ch in paranthesis:
                stack.append(ch)
            else:
                if not stack or paranthesis[stack[-1]] != ch:
                    return False
                else:
                    stack.pop()
        
        return True if not stack else False
'''
[(({[[({

if opening ch append stack
if closing ch, take top stack el. If opposite pop otherwise return false 
'''