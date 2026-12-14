# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        
        dummy = ListNode(0, head)

        prevL, L = dummy, head

        for i in range(left - 1):
            prevL = prevL.next
            L = L.next

        prev = None
        for i in range(right - left + 1):
            nxt = L.next
            L.next = prev
            prev = L
            L = nxt

        prevL.next.next = L
        prevL.next = prev

        return dummy.next