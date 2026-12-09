# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        leftPrev, cur = dummy, head

        # Two for loops below do <= n operations as left and right are both <= n
        # O(n) - time, where n is the number of nodes

        # Identify the node at postion left and the node just before that
        for _ in range(left - 1):
            leftPrev = leftPrev.next
            cur = cur.next

        # cur is the node at position left
        # leftPrev is the node just before cur
        # reverse nodes starting from the node at position left up until the node at position right
        prev = None
        for _ in range(right - left + 1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        leftPrev.next.next = cur
        leftPrev.next = prev

        return dummy.next

# Time Complexity: O(n)
# Space Comppexity: O(1)


'''

Test

Case 1:

5 -> 6 -> 7 -> 8 -> 9

dummy = 0 -> 5 -> 6 -> 7 -> 8 -> 9
left, right = 2, 4

for loop in range 1 
after all iterations
leftPrev = 5
cur = 6

prev = None
for loop in range(3)

1st iteration
nxt = 7
6 -> None
prev = 6
cur = 7

2nd iteration
nxt = 8
7 -> 6 -> None
prev = 7
cur = 8

3rd iteration
nxt = 9
8 -> 7 -> 6 -> None
prev = 8
cur = 9

6 -> 9
5 -> 8
0 -> 5 -> 8 -> 7 -> 6 -> 9

return 5 -> 8 -> 7 -> 6 -> 9


Case 2:

5 -> 6 -> 7

dummy = 0 -> 5 -> 6 -> 7
left, right = 1, 3

leftPrev = 0, 5
for loop in range(0) doesn't run at all

prev = None
for _ in range(3):

1st iteration
nxt = 6
5 -> None
prev = 5
cur = 6

2nd iteration
nxt = 7
6 -> 5 -> None
prev = 6
cur = 7

3rd iteration
nxt = None
7 -> 6 -> 5 -> None
prev = 7
cur = None

5 -> None
0 -> 7
0 -> 7 -> 6 -> 5 -> None

return 7 -> 6 -> 5 -> None

Case 3:

5 -> 6 -> 7

dummy = 0 -> 5 -> 6 -> 7
left, right = 1, 2

leftPrev, cur = 0, 5
for _ in range(0) doesn't run at all

prev = None
for _ in range(2)

1st iteration
nxt = 6
5 -> None
prev = 5
cur = 6

2nd iteration
nxt = 7
6 -> 5 -> None
prev = 6
cur = 7

5 -> 7
0 -> 6
0 -> 6 -> 5 -> 7 -> None

return  6 -> 5 -> 7 -> None

Case 4:

5 -> 6 -> 7

dummy = 0 -> 5 -> 6 -> 7
left, right = 2, 3

leftPrev, cur = 0, 5

for _ in range(1):
after all iterations
leftPrev = 5
cur = 6

prev = None

for _ in range(2)

1st iteration
nxt = 7
6 -> None
prev = 6
cur = 7

2nd iteration
nxt = None
7 -> 6 -> None
prev = 7
cur = None

6 -> None
5 -> 7
0 -> 5 -> 7 -> 6 -> None

return 5 -> 7 -> 6 -> None

Case 5:
[5, 6, 7]

left, right = 2, 2

dummy = 0 -> 5 -> 6 -> 7
leftPrev, cur = 0, 5

for _ in range(1):
after all iteartions
leftPrev = 5
cur = 6

prev = None
for _ in range(1)

1st iteration
nxt = 7
6 -> None
prev = 6
cur = 7

6 -> 7
5 -> 6
0 -> 5 -> 6 -> 7 -> None

return 5 -> 6 -> 7 -> None





'''