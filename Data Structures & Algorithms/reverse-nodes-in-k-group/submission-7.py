# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupPrev = dummy

        # It goes through each node 2 times -> O(2 * n) -> O(n) - time, where n is the number of nodes
        while True:
            # O(k) - time
            kth = self.getkth(groupPrev, k)
            if not kth:
                break

            groupNext = kth.next

            prev = groupNext
            cur = groupPrev.next
            # O(k) - time
            while cur is not groupNext:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp

        return dummy.next

    def getkth(self, node: ListNode, k: int) -> ListNode:
        while node and k > 0:
            node = node.next
            k -= 1

        return node

# Time Complexity: O(n)
# Space Complexity: O(1)


'''

Test

Case 1:

1 -> 2 -> 3 -> 4 -> 5 -> 6  k = 2

dummy = 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6
groupPrev = 0

while


1st iteration
kth = 2
groupNext = 3

prev = 3
cur = 1
while cur is not groupNext - reverse
2 -> 1 -> 3 -> 4 -> 5 -> 6

tmp = 1
0 -> 2 -> 1 -> 3 -> 4 -> 5 -> 6
groupPrev = 1


2nd iteration
kth = 4
groupNext = 5

prev = 5
cur = 3
while cur is not groupNext - reverse
4 -> 3 -> 5 -> 6

tmp = 3
0 -> 2 -> 1 -> 4 -> 3 -> 5 -> 6
groupPrev = 3


3rd iteration
kth = 6
groupNext = None

prev = None
cur = 5
while cur is not groupNext - reverse
6 -> 5 -> None

tmp = 5
0 -> 2 -> 1 -> 4 -> 3 -> 6 -> 5 -> None
groupPrev = 5


4th iteration
kth = None
break

return 2 -> 1 -> 4 -> 3 -> 6 -> 5 -> None


Case 2:
5 -> 6 -> 7 -> 8  k = 3

dummy = 0 -> 5 -> 6 -> 7 -> 8
groupPrev = 0

while True


1st iteration
kth = 7
groupNext = 8

prev = 8
cur = 5
while cur is not groupNext - reverse
7 -> 6 -> 5 -> 8

tmp = 5
0 -> 7 -> 6 -> 5 -> 8
groupPrev = 5


2nd iteration
kth = None
break

return 7 -> 6 -> 5 -> 8


Case 3:

1 -> 2 -> 3 k = 1

dummy = 0 -> 1 -> 2 -> 3
groupPrev = 0

while True


1st iteration
kth = 1
groupNext = 2

prev = 2
cur = 1
while cur is not groupNext
1 -> 2

tmp = 1
0 -> 1 -> 2 -> 3
groupPrev = 1


2nd iteration
kth = 2
groupNext = 3

prev = 3
cur = 2
while cur is not groupNext
2 -> 3

tmp = 2
0 -> 1 -> 2 -> 3
groupPrev = 2


3rd iteration
kth = 3
groupNext = None

prev = None
cur = 3
while cur is not groupNext - reverse
3 -> None

tmp = 3
0 -> 1 -> 2 -> 3
groupPrev = 3


4th iteration
kth = None
break


return 1 -> 2 -> 3



Case 4:

5 -> None k = 1

dummy = 0 -> 5 -> None
groupPrev = 0

while True


1st iteration
kth = 5
groupNext = None

prev = None
cur = 5
while cur is not groupNext - reverse
5 -> None

tmp = 5
0 -> 5 -> None
groupPrev = 5


2nd iteration
kth = None
break


return 5 -> None


'''