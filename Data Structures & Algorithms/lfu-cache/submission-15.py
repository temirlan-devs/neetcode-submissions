from collections import defaultdict

class ListNode:
    def __init__(self, key, val):
        self.key, self.val, self.freq = key, val, 1
        self.next = self.prev = None

class LinkedList:
    def __init__(self):
        self.lru, self.mru = ListNode(0, 0), ListNode(0, 0)
        self.lru.next, self.mru.prev = self.mru, self.lru
        self.size = 0

    def length(self) -> None:
        return self.size

    def pushRight(self, node: ListNode) -> None:
        prv, nxt = self.mru.prev, self.mru

        prv.next = nxt.prev = node
        node.next, node.prev = nxt, prv
        self.size += 1

    def pop(self, node: ListNode) -> None:
        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv
        self.size -= 1

    def popLeft(self) -> ListNode:
        node = self.lru.next
        self.pop(node)
        return node

class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.minFreq = 0
        self.nodeMap = {} # key -> node
        self.freqMap = defaultdict(LinkedList) # freq -> linked list

    def counter(self, node: ListNode) -> None:
        freq = node.freq
        self.freqMap[freq].pop(node)

        if self.freqMap[freq].length() == 0:
            del self.freqMap[freq]
            if freq == self.minFreq:
                self.minFreq += 1

        node.freq += 1
        self.freqMap[node.freq].pushRight(node)

    def get(self, key: int) -> int:
        if key in self.nodeMap:
            node = self.nodeMap[key]
            self.counter(node)
            return node.val

        return -1
        

    def put(self, key: int, value: int) -> None:
        
        if key in self.nodeMap:
            node = self.nodeMap[key]
            node.val = value
            self.counter(node)
            return

        if len(self.nodeMap) == self.cap:
            node = self.freqMap[self.minFreq].popLeft()
            if self.freqMap[self.minFreq].length() == 0:
                del self.freqMap[self.minFreq]
            del self.nodeMap[node.key]
        
        node = ListNode(key, value)
        self.minFreq = 1
        self.nodeMap[key] = node
        self.freqMap[1].pushRight(node)


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)