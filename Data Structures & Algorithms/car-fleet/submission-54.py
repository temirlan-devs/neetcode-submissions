class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    
        pos_speed = list(zip(position, speed))


        pos_speed.sort(reverse = True)

        stack = []

        for (pos, sp) in pos_speed:
            remainingDistance = target - pos
            remainingTime = remainingDistance / sp

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)

        return len(stack)      