class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(left, right, s):
            while left < right:
                if s[left] != s[right]:
                    return False
                
                left += 1
                right -= 1
            
            return True
        
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return isPalindrome(left + 1, right, s) or isPalindrome(left, right - 1, s)
    
            left += 1
            right -= 1
        
        return True