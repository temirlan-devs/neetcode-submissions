class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyCircularQueue:

    def __init__(self, k: int):
        self.cap = k
        self.head, self.tail = ListNode(0), ListNode(0)
        self.head.next, self.tail.prev = self.tail, self.head

    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False

        node, prv, nxt = ListNode(value), self.tail.prev, self.tail
        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt
        self.cap -= 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty(): return False

        node = self.head.next
        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv
        self.cap += 1
        return True


    def Front(self) -> int:
        if self.isEmpty(): return -1
        return self.head.next.val

    def Rear(self) -> int:
        if self.isEmpty(): return -1
        return self.tail.prev.val

    def isEmpty(self) -> bool:
        return self.head.next is self.tail

    def isFull(self) -> bool:
        return not self.cap


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()