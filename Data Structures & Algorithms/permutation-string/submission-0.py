class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        s1c = Counter(s1)
        s2c = Counter()

        for right in range(len(s2)):
            s2c[s2[right]] += 1

            while right - left + 1 > len(s1):
                s2c[s2[left]] -= 1
                left += 1
            
            if s1c == s2c:
                return True
        
        return False