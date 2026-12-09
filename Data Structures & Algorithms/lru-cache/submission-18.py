class ListNode:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.lru, self.mru = ListNode(0, 0), ListNode(0, 0)
        self.lru.next, self.mru.prev = self.mru, self.lru

        self.capacity = capacity
        self.hashmap = {}

    def insert(self, node: ListNode) -> None:
        prv, nxt = self.mru.prev, self.mru

        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt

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

        

        
