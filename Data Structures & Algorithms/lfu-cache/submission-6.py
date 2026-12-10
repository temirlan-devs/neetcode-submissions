class ListNode:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.next = self.prev = None
        self.freq = 1

class LinkedList:
    def __init__(self):
        self.lru, self.mru = ListNode(0, 0), ListNode(0, 0)
        self.lru.next, self.mru.prev = self.mru, self.lru
        self.size = 0

    def length(self) -> int:
        return self.size

    def pop(self, node: ListNode) -> None:
        if self.length() == 0:
            return

        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv
        self.size -= 1

    def popLeft(self) -> ListNode:
        if self.length() == 0:
            return
        
        node = self.lru.next
        self.pop(node)
        return node

    def pushRight(self, node: ListNode) -> None:
        prv, nxt = self.mru.prev, self.mru

        prv.next = nxt.prev = node
        node.prev, node.next = prv, nxt
        self.size += 1 


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodeMap = {} # key -> node
        self.listMap = defaultdict(LinkedList) # freq -> linked list
        self.lfuCnt = 0

    def counter(self, node: ListNode) -> None:
        cnt = self.nodeMap[node.key].freq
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
            return
        
        if len(self.nodeMap) == self.cap:
            removed = self.listMap[self.lfuCnt].popLeft()
            del self.nodeMap[removed.key]
            # self.nodeMap.pop(removed)
        
        node = ListNode(key, value)
        self.lfuCnt = 1
        self.nodeMap[key] = node
        self.listMap[1].pushRight(node)


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)