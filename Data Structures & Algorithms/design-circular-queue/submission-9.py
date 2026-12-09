class ListNode:
    # O(1) - time
    def __init__(self, val, nxt, prv):
        self.val, self.next, self.prev = val, nxt, prv

class MyCircularQueue:

    # O(1) - time
    def __init__(self, k: int):
        self.space = k
        self.left = ListNode(0, None, None)
        self.right = ListNode(0, None, self.left)
        self.left.next = self.right        

    # O(1) - time
    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False

        cur = ListNode(value, self.right, self.right.prev)
        self.right.prev.next = cur
        self.right.prev = cur
        self.space -= 1

        return True

    # O(1) - time
    def deQueue(self) -> bool:
        if self.isEmpty(): return False

        self.left.next = self.left.next.next
        self.left.next.prev = self.left
        self.space += 1

        return True
        
    # O(1) - time
    def Front(self) -> int:
        if self.isEmpty(): return -1

        return self.left.next.val

    # O(1) - time
    def Rear(self) -> int:
        if self.isEmpty(): return -1

        return self.right.prev.val
        
    # O(1) - time
    def isEmpty(self) -> bool:
        return self.left.next is self.right

    # O(1) - time
    def isFull(self) -> bool:
        return not self.space

# Time Complexity: O(1) for all methods
# Space Complexity: O(n), where n is the size of the queue
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()

'''

Test

MyCircularQueue(3):

0 <-> 0
space = 3

enQueue(1):

0 <- 1 -> 0
0 <-> 1 -> 0
0 <-> 1 <-> 0
space = 2

0 <-> 1 <-> 0
return True 

enQueue(2):

1 <- 2 -> 0
1 <-> 2 -> 0
1 <-> 2 <-> 0
space = 1

0 <-> 1 <-> 2 <-> 0
return True

enQueue(3):

2 <- 3 -> 0
2 <-> 3 -> 0
2 <-> 3 <-> 0
space = 0

0 <-> 1 <-> 2 <-> 3 <-> 0
return True

front():
return 1

rear():
return 3

isEmpty():
return false

isFull():
return True

enQueue(4):
full -> return False

deQueue():

0 -> 2
0 <-> 2
space = 1

0 <-> 2 <-> 3 <-> 0
return True

enQueue(4):

3 <- 4 -> 0
3 <-> 4 -> 0
3 <-> 4 <-> 0
space = 0

0 <-> 2 <-> 3 <-> 4 <-> 0
return True

deQueue()
0 -> 3
0 <-> 3
space = 1

0 <-> 3 <-> 4 <-> 0
return True

deQueue():
0 -> 4
0 <-> 4
space = 2

0 <-> 4 <-> 0
return True

deQueue():
0 -> 0
0 <-> 0
space = 3

return True

isEmpty():
return True

isFull():
return False

deQueue():
empty -> return False

front():
empty -> return -1

rear():
empty -> return -1



'''

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()