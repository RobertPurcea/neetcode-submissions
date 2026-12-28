class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                el_i = stack[-1]
                res[el_i] = i - el_i
                stack.pop()
            
            stack.append(i)
        
        return res

'''
[30,28,25,29,36,35,40,28]
stack [0 1 2]
res [None 2 1]



res[i] = number of days until bigger temp for the ith day
any max > res[i]

[30,28,25,29,36,35,40,28]

[30]
[30, 28]
30 28 25
36
40
28??


'''