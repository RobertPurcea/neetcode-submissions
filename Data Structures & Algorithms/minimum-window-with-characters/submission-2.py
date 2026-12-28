class Solution:
    def minWindow(self, s: str, t: str) -> str:
        counter_t = Counter(t)
        counter_s = Counter()

        start = None
        min_len = float('inf')
        matched_chars = 0

        left = 0
        for right in range(len(s)):
            counter_s[s[right]] += 1

            if counter_t[s[right]] > 0 and counter_s[s[right]] <= counter_t[s[right]]:
                matched_chars += 1

            while matched_chars == len(t):
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                counter_s[s[left]] -= 1
                if counter_t[s[left]] > 0 and counter_s[s[left]] < counter_t[s[left]]:
                    matched_chars -= 1
                left += 1

        return '' if min_len == float('inf') else s[start:start+min_len]
