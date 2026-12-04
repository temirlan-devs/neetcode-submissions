# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        cur = dummy

        carry = 0

        # O(max(m, n)) - time, where m is the number of nodes in l1 and n is the number of nodes in l2
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10
            cur.next = ListNode(val)

            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next

# Time Complexity: O(max(m, n))
# Space Complexity:
# Total: O(max(m, n)), because we create new node each iteration
# Auxiliary: O(1), because we return the resulting nodes that we have created

'''

Test

Case 1:
l1 = [1]
l2 = [2]

1 -> None
2 -> None

dummy = 0
cur = dummy
0 -> None

while 

1st iteration
v1 = 1
v2 = 2

val = 3
carry = 0
val = 3
0 -> 3

cur = 3
l1 = None
l2 = None

return 3

Case 2:
l1 = [5]
l2 = [5]

5 -> None
5 -> None

dummy = 0
cur = dummy
0 -> None

while

1st iteration
v1 = 5
v2 = 5

val = 10
carry = 1
val = 0
0 -> 0

cur = 0
l1 = None
l2 = None

2nd iteration
v1 = 0
v2 = 0

val = 1
carry = 0
val = 1
0 -> 0 -> 1

cur = 1
l1 = None
l2 = None

return 0 -> 1

Case 3:
l1 = [1, 2]
l2 = [2, 3]

1 -> 2
2 -> 3

dummy = 0
cur = dummy
0 -> None

while 

1st iteration
v1 = 1
v2 = 2

val = 3
carry = 0
val = 3
0 -> 3

cur = 3
l1 = 2
l2 = 3


2nd iteration
v1 = 2
v2 = 3

val = 5
carry = 0
val = 5
0 -> 3 -> 5

cur = 5
l1 = None
l2 = None

return 3 -> 5


Case 4:
l1 = [1, 2]
l2 = [1, 9, 3]

1 -> 2
1 -> 9 -> 3

dummy = 0
cur = dummy
0 -> None

while 

1st iteration
v1 = 1
v2 = 1

val = 2
carry = 0
val = 2
0 -> 2

cur = 2
l1 = 2
l2 = 9


2nd iteration
v1 = 2
v2 = 9

val = 11
carry = 1
val = 1
0 -> 2 -> 1

cur = 1
l1 = None
l2 = 3


3rd iteration
v1 = 0
v2 = 3

val = 4
carry = 0
val = 4
0 -> 2 -> 1 -> 4

cur = 4
l1 = None
l2 = None

return 2 -> 1 -> 4



'''

