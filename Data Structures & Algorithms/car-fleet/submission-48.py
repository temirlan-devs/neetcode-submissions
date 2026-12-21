class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        n = len(position)
        p = []
        for i in range(n):
            p.append((position[i], speed[i]))

        p.sort(reverse=True)

        stack = []


        for c in p:
            targetDiff = target - c[0]
            timeDiff = targetDiff / c[1]
            
            if not stack or timeDiff > stack[-1]:
                stack.append(timeDiff)

        return len(stack)