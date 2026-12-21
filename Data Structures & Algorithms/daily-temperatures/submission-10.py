class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):

            while stack and t > stack[-1][1]:
                tmp = stack.pop()
                res[tmp[0]] = i - tmp[0]


            stack.append((i, t))        

        return res