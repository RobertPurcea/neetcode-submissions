class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for i in range(len(strs[0])):
            curr_ch = strs[0][i]

            for str in strs[1:]:
                if len(str) <= i or str[i] != curr_ch:
                    return str[:i]

        return strs[0]

