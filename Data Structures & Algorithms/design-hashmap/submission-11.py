class ListNode:
    def __init__(self, key = 0, val = 0):
        self.key = key
        self.val = val
        self.next = None

capacity = 10000

class MyHashMap:

    def __init__(self):
        self.hashmap = [ListNode() for _ in range(capacity)]

    def put(self, key: int, value: int) -> None:
        index = key % capacity

        cur = self.hashmap[index]

        while cur.next:
            if cur.next.key == key:
                cur.next.val = value
                return
            cur = cur.next

        cur.next = ListNode(key, value)

    def get(self, key: int) -> int:
        index = key % capacity

        cur = self.hashmap[index]

        while cur.next:
            if cur.next.key == key:
                return cur.next.val
            cur = cur.next

        return -1

    def remove(self, key: int) -> None:
        index = key % capacity

        cur = self.hashmap[index]

        while cur.next:
            if cur.next.key == key:
                cur.next = cur.next.next
                return
            cur = cur.next

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)