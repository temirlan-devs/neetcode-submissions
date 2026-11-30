class ListNode:
    def __init__(self, key):
        self.key = key
        self.next = None

class MyHashSet:

    capacity = 10000

    def __init__(self):
        self.myset = [ListNode(0) for _ in range(MyHashSet.capacity)]


    def add(self, key: int) -> None:
        index = key % self.capacity

        cur = self.myset[index]

        while cur.next:
            if cur.next.key == key:
                return
            cur = cur.next

        cur.next = ListNode(key)
        

    def remove(self, key: int) -> None:
        index = key % self.capacity

        cur = self.myset[index]

        while cur.next:
            if cur.next.key == key:
                cur.next = cur.next.next
                return
            cur = cur.next


    def contains(self, key: int) -> bool:
        index = key % self.capacity

        cur = self.myset[index]
        
        while cur.next:
            if cur.next.key == key:
                return True
            cur = cur.next

        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)