# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        # point slow at the last element of the first half
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # points to the beginning of the second half we want to reverse
        second  = slow.next
        # point the end of the first half to none so it is its own chain
        slow.next = None

        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        # points to the beginning of the reversed second half
        second = prev
        first = head

        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
        
            