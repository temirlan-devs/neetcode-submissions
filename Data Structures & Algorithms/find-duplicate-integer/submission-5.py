class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0

        # find the meeting point
        # O(n) - time, where n is the number of nodes. slow does <= n steps and fast <= 2n steps
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # find the entrance
        slow2 = 0
        # O(n) - time, where n is the number of nodes. slow2 does the P steps, which is <= n. Same for slow
        while True:
            slow2 = nums[slow2]
            slow = nums[slow]
            if slow2 == slow:
                return slow

# Time Complexity: O(n)
# Space Complexity: O(1)

        

'''

Test

Case 1:
[1, 1]

0 -> 1 -> 1

slow, fast = 0, 0

while

1st iteartion
slow = 1
fast = 1

slow2 = 0

while

1st iteration
slow2 = 1
slow = 1

return 1

Case 2:
[1, 2, 2]

0 -> 1 -> 2 -> 2

slow, fast = 0, 0

while

1st iteartion
slow = 1
fast = 2

2nd iteariton
slow = 2
fast = 2

slow2 = 0

while 

1st iteartion
slow2 = 1
slow = 2

2nd iteariton
slow2 = 2
slow = 2

return 2

Case 3:
[1, 2, 3, 4, 3, 5]; 0 -> 1 -> 2 -> 3 -> 4 -> 3

slow, fast = 0, 0

while

1st iteration
slow = 1
fast = 2

2nd iteration
slow = 2
fast = 4

3rd iteartion
slow = 3
fast = 4

4th itartion
slow = 4
fast = 4

slow2 = 0

while

1st iteariton
slow2 = 1
slow = 3

2nd iteration
slow2 = 2
slow = 4

3rd iteration
slow2 = 3
slow = 3

return 3
'''
