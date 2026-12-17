class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        if not s or len(s) == 1:
            return True

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            
            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].upper() == s[right].upper():
                left += 1
                right -= 1
            else:
                return False
        
        return True