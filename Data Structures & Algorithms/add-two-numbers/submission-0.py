# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        cur = l1
        prev = None

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        l1number = 0
        cur = prev
        while cur:
            l1number = l1number * 10 + cur.val
            cur = cur.next

        
        cur = l2
        prev = None
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        l2number = 0
        cur = prev
        while cur:
            l2number = l2number * 10 + cur.val
            cur = cur.next

        total = l1number + l2number
        total = str(total)

        print(total)

        dummy = ListNode(0)
        tail = dummy
        for i in range(len(total) - 1, -1, -1):
            node = ListNode(total[i])
            nextnode = ListNode(total[i - 1]) if (i - 1) >= 0 else None
            tail.next = node
            node.next = nextnode
            tail = tail.next

        return dummy.next

        