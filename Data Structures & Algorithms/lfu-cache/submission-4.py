class ListNode:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.freq = 1
        self.next = self.prev = None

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

    def pushRight(self, node: ListNode):
        prv, nxt = self.mru.prev, self.mru

        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt
        self.size += 1


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodeMap = {} # key -> node(key, val, freq)
        self.listMap = defaultdict(LinkedList) # freq -> linked list
        self.lfuCnt = 0

    def counter(self, node):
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

        node = self.nodeMap[key]
        self.counter(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        
        if key in self.nodeMap:
            node = self.nodeMap[key]
            node.val = value
            self.counter(node)
            return None

        if len(self.nodeMap) == self.cap:
            removedNode = self.listMap[self.lfuCnt].popLeft()
            del self.nodeMap[removedNode.key]

        node = ListNode(key, value)
        self.lfuCnt = 1
        self.listMap[1].pushRight(node)
        self.nodeMap[key] = node



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)