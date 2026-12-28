class Solution:
    def isValid(self, s: str) -> bool:
        # Stack to keep track of opening brackets
        stack = []

        # Set of valid bracket pairs
        valid_pairs = {'()'}

        # Iterate through each character in the string
        for char in s:
            # If it's an opening bracket, push it onto the stack
            if char in '(':
                stack.append(char)
            # If it's a closing bracket
            else:
                # Check if stack is empty (no matching opening bracket)
                # or if the top opening bracket doesn't match with current closing bracket
                if not stack or stack[-1] + char not in valid_pairs:
                    return False

                # Valid matching pair found, remove the opening bracket from stack
                stack.pop()
        # All brackets are valid if stack is empty (all opening brackets were matched)
        return not stack

    def generateParenthesis(self, n: int) -> List[str]:
        paranthesis = ['(', ')']
        max_p = n * 2
        res = []

        def dfs(count: int, curr_sol: str):
            if count >= max_p:
                if self.isValid(curr_sol):
                    res.append(curr_sol)
                else:
                    return None

            for p in paranthesis:
                dfs(count + 1, curr_sol + p)

        dfs(0, '')

        return res


'''
3

(
    ()
        ()(
            ()()
            ()((
    ((
        (()
            (())
        (((
            ((((


'''