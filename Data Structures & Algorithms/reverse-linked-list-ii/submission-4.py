# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)

        prevL = dummy
        start = head
        for i in range(1, left):
            print("hey")
            prevL = start
            start = start.next

        print("hey")

        end = start
        for i in range(1, right - left + 1):
            end = end.next

        print("hey")

        stop = prev = end.next
        cur = start
        while cur != stop:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt 

        prevL.next = prev

        return dummy.next