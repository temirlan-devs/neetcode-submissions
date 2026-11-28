class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pair = [[0] * 2 for _ in range(len(position))]
        for i, (p, s) in enumerate(zip(position, speed)):
            # pair.append((p, s))
            pair[i][0] = p
            pair[i][1] = s

        pair.sort(reverse=True)
        stack = []
        for p, s in pair:
            remainingDistance = target - p
            remainingTime = remainingDistance / s

            if not stack or stack[-1] < remainingTime:
                stack.append(remainingTime)

        return len(stack)