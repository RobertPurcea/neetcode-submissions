class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        def is_valid_counter(c, k) -> bool:
            i = 0
            count = k

            for key, freq in c.most_common():
                if i == 0:
                    i += 1
                    continue
                elif freq > 0:
                    count -= freq
            
            return count >= 0



        left = 0
        c = 0
        state = Counter()

        for right in range(len(s)):
            state[s[right]] += 1

            common = state.most_common(2)
            
            while not is_valid_counter(state, k):
                state[s[left]] -= 1
                if state[s[left]] <= 0:
                    del state[s[left]]
                left += 1
            
            # update c when state is valid
            c = max(c, right - left + 1)

        return c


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