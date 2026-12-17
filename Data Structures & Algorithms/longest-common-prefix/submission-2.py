class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]

        for str in strs:
            i = 0

            prefix = prefix[:len(str)]
            while i < len(prefix):
                if prefix[i] == str[i]:
                    i += 1
                    continue
                else:
                    prefix = prefix[:i]
                
        return prefix
            
