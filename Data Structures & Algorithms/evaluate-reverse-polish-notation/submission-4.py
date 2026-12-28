class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = "+-/*"

        stack = []
        for token in tokens:
            if token in operators:
                computed_value = None

                first_el = int(stack[-2])
                last_el = int(stack[-1])

                if token == operators[0]:
                    computed_value = first_el + last_el
                elif token == operators[1]:
                    computed_value = first_el - last_el
                elif token == operators[2]:
                    computed_value = int(first_el / last_el)
                else:
                    computed_value = first_el * last_el

                stack.pop()
                stack.pop()
                stack.append(computed_value)
            else:
                stack.append(token)

        return int(stack[-1]) if stack else 0
