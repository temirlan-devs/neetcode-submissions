class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.lru = ListNode(0, 0)
        self.mru = ListNode(0, 0)
        self.lru.next = self.mru
        self.mru.prev = self.lru

        self.capacity = capacity
        self.hashmap = {}

    def insert(self, node: ListNode) -> None:
        prv, nxt = self.mru.prev, self.mru

        prv.next = node
        node.prev = prv
        node.next = nxt
        nxt.prev = node
        

    def remove(self, node: ListNode) -> None:
        prv, nxt = node.prev, node.next

        prv.next = nxt
        nxt.prev = prv
        

    def get(self, key: int) -> int:
        if key in self.hashmap:
            node = self.hashmap[key]
            self.remove(node)
            self.insert(node)
            return node.val
        
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
        
        node = ListNode(key, value)
        self.insert(node)
        self.hashmap[key] = node

        if len(self.hashmap) > self.capacity:
            nodeToRemove = self.lru.next
            self.remove(nodeToRemove)
            del self.hashmap[nodeToRemove.key]

        

        
