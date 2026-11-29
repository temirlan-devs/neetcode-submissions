class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        '''
        pair = [[0] * 2 for _ in range(len(position))]

        paired = zip(position, speed) # (pos, speed), ..., (pos, speed)
        paired_enumerated = enumerate(paired) # (i, (pos, speed)), ..., (i, (pos, speed))

        for i, (pos, speed) in paired_enumerated:
            pair[i][0] = pos
            pair[i][1] = speed
        '''


        pair = []
        for i in range(len(position)):
            pair.append((position[i], speed[i]))

        
        pair.sort(reverse=True)
        stack = []

        for (pos, speed) in pair:
            remainingDistance = target - pos
            remainingTime = remainingDistance / speed

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)
            
        return len(stack)