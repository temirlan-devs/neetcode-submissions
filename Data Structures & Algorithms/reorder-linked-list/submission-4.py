# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # find the middle
        slow, fast = head, head.next

        # O(n / 2) -> O(n) - time, where n is the number of nodes
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse the second half
        second = slow.next
        prev = slow.next = None

        # O(n / 2) -> O(n) - time
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        # merge two halfs
        first, second = head, prev
        
        # O(n / 2) -> O(n) - time
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

# Time Complexity: O(n)
# Space Complexity: O(1)



'''

Test

Case 1:
1

slow, fast = 1, None

second = None
prev = None
1 -> None

first, second = 1, None

Result: 1 -> None

Case 2:
1 -> 2

slow, fast = 1, 2

second = 2
prev = None
1 -> None

while second:

1st iteration
nxt = None
2 -> None
prev = 2
second = None

first, second = 1, 2

while second

1st iteration
tmp1, tmp2 = None, None
1 -> 2
1 -> 2 -> None
first, second = None, None

Result: 1 -> 2 -> None

Case 3:
1 -> 2 -> 3

slow, fast = 1, 2

find middle: slow = 2

second = 3
prev = None
1 -> 2 -> None

while second

1st iteration
nxt = None
3 -> None
prev = 3
second = None

first, second = 1, 3

while second

1st iteration
tmp1, tmp2 = 2, None
1 -> 3
1 -> 3 -> 2
first, second = 2, None

Result: 1 -> 3 -> 2

Case 4:
1 -> 2 -> 3 -> 4

slow, fast = 1, 2

find middle: slow = 2

second = 3
prev = None
1 -> 2 -> None

while second:

1st iteration
nxt = 4
3 -> None
prev = 3
second = 4

2nd iteration
nxt = None
4 -> 3 -> None
prev = 4
second = None

first, second = 1, 4

while second:

1st iteration
tmp1, tmp2 = 2, 3
1 -> 4
1 -> 4 -> 2
first, second = 2, 3

2nd iteration
tmp1, tmp2 = None, None
1 -> 4 -> 2 -> 3
1 -> 4 -> 2 -> 3 -> None
first, second = None, None

Result: 1 -> 4 -> 2 -> 3 -> None



'''

        
        