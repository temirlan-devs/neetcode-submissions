class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            cur = temperatures[i]
            while stack and stack[-1][1] < cur:
                popped = stack.pop()
                index = popped[0]
                result[index] = i - index

            stack.append((i, cur))

        return result