class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        num_to_letters = {
            "2": 'abc',
            "3": 'def',
            "4": 'ghi',
            "5": 'jkl',
            "6": 'mno',
            "7": 'pqrs',
            "8": 'tuv',
            "9": 'wxyz'
        }

        def dfs(digits, res, curr):
            if not digits:
                return res.append(curr) if curr else None

            curr_digit = digits[0]
            all_curr_possible_letters = num_to_letters[curr_digit]

            for letter in all_curr_possible_letters:
                curr += letter
                dfs(digits[1:], res, curr)
                curr = curr[:-1]

        res = []
        dfs(digits, res, '')
        return res


'''
235

a   b    c
d e f 


'''