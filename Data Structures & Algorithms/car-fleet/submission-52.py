class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pos_sp = list(zip(position, speed))

        pos_sp.sort(reverse = True)

        stack = []

        for (pos, sp) in pos_sp:
            remainingDistance = target - pos
            remainingTime = remainingDistance / sp

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)

        return len(stack)