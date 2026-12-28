class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_len = 0
        state = Counter()
        max_freq = 0

        for right in range(len(s)):
            state[s[right]] += 1

            max_freq = max(max_freq, state[s[right]])
            
            while right - left + 1 - max_freq > k:
                state[s[left]] -= 1
                if state[s[left]] <= 0:
                    del state[s[left]]
                left += 1
            
            max_len = max(max_len, right - left + 1)

        return max_len


'''
change at most k characters 

longest substring with a single character 

ABBCDBBEEF
a - 3
B - 4
C - 3
D - 3
B - 4

len of highest freq character
all other combined <= 2

'''