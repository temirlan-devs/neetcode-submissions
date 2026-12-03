# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)

        left, right = dummy, head

        # O(n) - time
        for _ in range(n):
            right = right.next

        # O(sz - n) - time, where sz is the number of node and n is the nth node from the end of the list to be deleted
        while right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next

# Time Complexity: O(sz) - time
# Space Complexity: O(1)

'''

Test

Case 1:
[1] n = 1

dummy = 0
0 -> 1 -> None

left, right = 0, 1

for loop
right = None

0 -> None

return None

Case 2:
[1, 2]  n = 1

dummy = 0
0 -> 1 -> 2 -> None

left, right = 0, 1

for loop
right = 2

while right
right = None
left = 1

0 -> 1 -> None

return 1

Case 3:
[1, 2] n = 2

dummy = 0
0 -> 1 -> 2 -> None

for loop
right = None

0 -> 2 -> None

return 2

Case 4:
[1, 2, 3] n = 2

dummy = 0
0 -> 1 -> 2 -> 3 -> None

for loop
right = 3

while right:
right = None
left = 1

0 -> 1 -> 3 -> None

return 1

Case 5:
[1, 2, 3] n = 1

dummy = 0
0 -> 1 -> 2 -> 3 -> None

left, right = 0, 1

for loop
right = 2

while right:

1st iteration
right = 3
left = 1

2nd iteration
right = None
left = 2

0 -> 1 -> 2 -> None

return 1



'''