class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.map = dict()
        self.lru = ListNode(0, 0)
        self.mru = ListNode(0, 0)
        self.lru.next = self.mru
        self.mru.prev = self.lru
        self.capacity = capacity
        

    def remove(self, node: ListNode):
        prv, nxt = node.prev, node.next

        prv.next = nxt
        nxt.prev = prv

    def insert(self, node: ListNode):
        prv, nxt = self.mru.prev, self.mru

        prv.next = node
        node.prev = prv
        node.next = nxt
        nxt.prev = node

        

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self.remove(node)
            self.insert(node)
            return node.val

        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.remove(self.map[key])

        node = ListNode(key, value)
        self.insert(node)
        self.map[key] = node

        if len(self.map) > self.capacity:
            lru = self.lru.next
            self.remove(lru)
            del self.map[lru.key]


        
