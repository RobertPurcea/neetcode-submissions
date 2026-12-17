from collections import Counter 

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        state = Counter()
        max_len = 0

        for right in range(len(s)):
            state[s[right]] += 1

            while len(state) < right - left + 1:
                state[s[left]] -= 1
                if state[s[left]] == 0:
                    del state[s[left]]

                left += 1
            
            max_len = max(max_len, len(state))
            
        return max_len
