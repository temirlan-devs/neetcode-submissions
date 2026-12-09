class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.freq = 1
        self.next = None
        self.prev = None

class LinkedList:
    def __init__(self):
        self.lru, self.mru = ListNode(0, 0), ListNode(0, 0)
        self.lru.next, self.mru.prev = self.mru, self.lru
        self.size = 0

    def length(self):
        return self.size

    def pop(self, node: ListNode):
        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv
        self.size -= 1
    
    def popLeft(self):
        if self.length() == 0:
            return None

        node = self.lru.next
        self.pop(node)
        return node

    def pushRight(self, node):

        prv, nxt = self.mru.prev, self.mru

        prv.next = node
        node.prev = prv
        node.next = nxt
        nxt.prev = node
        self.size += 1

class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodeMap = {} # key -> node (key, val, freq)
        self.listMap = defaultdict(LinkedList)
        self.lfuCnt = 0

    def counter(self, node: ListNode):
        cnt = node.freq
        self.listMap[cnt].pop(node)

        if self.listMap[cnt].length() == 0:
            del self.listMap[cnt]
            if cnt == self.lfuCnt:
                self.lfuCnt += 1

        node.freq += 1
        self.listMap[node.freq].pushRight(node)
        

    def get(self, key: int) -> int:
        if key not in self.nodeMap:
            return -1

        self.counter(self.nodeMap[key])
        return self.nodeMap[key].val

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return None

        if key in self.nodeMap:
            node = self.nodeMap[key]
            node.val = value
            self.counter(node)
            return

        if len(self.nodeMap) == self.cap:
            node = self.listMap[self.lfuCnt].popLeft()
            del self.nodeMap[node.key]

        node = ListNode(key, value)
        self.nodeMap[key] = node
        self.listMap[1].pushRight(node)
        self.lfuCnt = 1

        

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)