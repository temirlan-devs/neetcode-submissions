class ListNode:
    def __init__(self, key, next = None, prev = None):
        self.key = key
        self.next = next
        self.prev = prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.left = ListNode(0)
        self.right = ListNode(0, None, self.left)
        self.left.next = self.right
        self.cap = k

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        
        node = ListNode(value)
        prv, nxt = self.right.prev, self.right
        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt
        self.cap -= 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        prv, nxt = self.left, self.left.next.next
        prv.next, nxt.prev = nxt, prv
        self.cap += 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.left.next.key

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        return self.right.prev.key

    def isEmpty(self) -> bool:
        return self.left.next is self.right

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