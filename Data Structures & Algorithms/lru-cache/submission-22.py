class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.lru, self.mru = ListNode(0, 0), ListNode(0, 0)
        self.lru.next, self.mru.prev = self.mru, self.lru
        self.cache = {}
        self.cap = capacity

    def insert(self, node: ListNode):
        prv, nxt = self.mru.prev, self.mru
        
        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt


    def remove(self, node: ListNode):
        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv
        

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        node = ListNode(key, value)
        self.insert(node)
        self.cache[key] = node

        if len(self.cache) > self.cap:
            node = self.lru.next
            self.remove(node)
            del self.cache[node.key]

        
