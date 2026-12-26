class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        '''
        pos_speed = [] # O(n) - space, where n is the length of position/speed

        # O(n) - time
        # zip(position, speed) itself is O(1) - time/space. Doing a for loop on it is what makes it O(n) time
        for (pos, sp) in zip(position, speed):
            pos_speed.append((pos, sp))
        '''

        # Short version of commented section above. 
        # O(n) - time for building a list
        # O(n) - space for having that list
        pos_speed = list(zip(position, speed))

        # O(nlogn) - time for sorting a list
        # O(n) - space for sorting a list
        pos_speed.sort(reverse=True)

        # O(n) - space. In worst case, each car is a single fleet
        stack = []

        # O(n) - time
        for (pos, sp) in pos_speed:
            remainingDestination = target - pos
            remainingTime = remainingDestination / sp

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)

        return len(stack)

# Time Complexity: O(nlogn + n) -> O(nlogn)
# Space Complexity: O(n)
