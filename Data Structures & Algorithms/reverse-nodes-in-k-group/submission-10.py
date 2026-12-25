# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        dummy = ListNode(0, head)
        groupPrev = dummy

        while True:
            kth = self.getkth(groupPrev, k)
            if not kth:
                break
            
            groupNext = kth.next

            cur = groupPrev.next
            prev = groupNext
            while cur != groupNext:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp

        return dummy.next

    def getkth(self, node: ListNode, k: int):

        while node and k > 0:
            node = node.next
            k -= 1

        return node