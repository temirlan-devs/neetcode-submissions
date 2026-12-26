class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        n = len(position)
        '''
        pos_speed = []

        for (pos, speed) in zip(position, speed):
            pos_speed.append((pos, speed))
        '''

        pos_speed = list(zip(position, speed))

        
        pos_speed.sort(reverse=True)
        stack = []

        for (pos, speed) in pos_speed:
            remainingDestination = target - pos
            remainingTime = remainingDestination / speed

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)

        return len(stack)
