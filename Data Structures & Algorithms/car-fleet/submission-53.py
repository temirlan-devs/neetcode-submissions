class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        # O(n) - time, where n is length of position/speed.
        # n iterations to build a list of combined pairs and then O(n) - space to store that list
        # pos_sp = list(zip(position, speed))

        pos_sp = []
        for (pos, sp) in zip(position, speed):
            pos_sp.append((pos, sp))

        # O(nlogn) - time. O(n) - space
        pos_sp.sort(reverse = True)

        # O(n) - space
        stack = []

        # O(n) - time
        for (pos, sp) in pos_sp:
            remainingDistance = target - pos
            remainingTime = remainingDistance / sp

            if not stack or remainingTime > stack[-1]:
                stack.append(remainingTime)

        return len(stack)

# Time Complexity: O(nlogn)
# Space Complexity: O(n)