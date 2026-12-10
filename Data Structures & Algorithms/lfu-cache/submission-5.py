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

'''

Test

Source of truth:
lfuCnt = 3

nodeMap:
5: (5, 5)(3)
7: (7, 7)(4)

listMap:
3: (0, 0) <-> (5, 5) <-> (0, 0)
4: (0, 0) <-> (7, 7) <-> (0, 0)



LFUCache(2):

cap = 2
nodeMap = {}
listMap = {}
lfuCnt = 0


put(5, 5):

node = (5, 5)
lfuCnt = 1
pushRight (5, 5) to listMap[1]: listMap: 1: (0, 0) <-> (5, 5) <-> (0, 0)
add (5, 5) to nodeMap[5]: nodeMap: 5: (5, 5)


put(6, 6):

node = (6, 6)
lfuCnt = 1
pushRight (6, 6) to listMap[1]: listMap: 1: (0, 0) <-> (5, 5) <-> (6, 6) <-> (0, 0)
add(6, 6) to nodeMap[6]: nodeMap: 6: (6, 6)


put(5, 5):

key in nodeMap
node = (5, 5)
node.val = 5
self.counter( (5, 5) ):
	cnt = 1
	pop (5, 5) from listMap; listMap: 1: (0, 0) <-> (6, 6) <-> (0, 0)
	node.freq = 2
	pushRight (5, 5) to listMap[2]: listMap: 2: (0, 0) <-> (5, 5) <-> (0, 0)
return None

put(7, 7):
nodeMap is full
popLeft from listMap[1]: removedNode = (6, 6)
listMap: 1:  (0, 0) <-> (0, 0)
delete (6, 6) from nodeMap

node = (7, 7)
lfuCnt = 1
pushRight (7, 7) to listMap[1]: 1: (0, 0) <-> (7, 7) <-> (0, 0)
add(7, 7) to nodeMap[7]: nodeMap: 7: (7, 7)


get(8):
8 not in nodeMap
return -1

get(7)
node = nodeMap[7] = (7, 7)

counter( (7, 7 ):
	cnt = 1
	pop (7, 7) from listMap[1]:  1: (0, 0) <-> (0, 0)
	length of listMap[1] is 0 -> delete listMap[1]
	cnt == lfuCnt -> lfuCnt = 2
	(7, 7).freq = 2
	pushRight (7, 7) to listMap[2]: 2: (0, 0) <-> (5, 5) <-> (7, 7) <-> (0, 0)
return 7

get(7)
node = nodeMap[7] = (7, 7)
counter ( (7, 7) ):
	cnt = 2
	pop (7, 7) from listMap[2]: 2: (0, 0) <-> (5, 5) <-> (0, 0)
	(7, 7).freq = 3
	pushRight (7, 7) to listMap[3]: 3: (0, 0) <-> (7, 7) <-> (0, 0)
return 7

get(7)
node = nodeMap[7] = (7, 7)
counter ( (7, 7) ):
	cnt = 3
	pop (7, 7) from listMap[3]: 3: (0, 0) <-> (0, 0)
	length of listMap[3] is 0 -> del listMap[3]
	(7, 7).freq = 4
	pushRight (7, 7) to listMap[4]: 4: (0, 0) <-> (7, 7) <-> (0, 0)
return 7

get(5)
node = nodeMap[5] = (5, 5)
counter ( (5, 5 ):
	cnt = 2
	pop (5, 5) from listMap[2]: 2: (0, 0)  <-> (0, 0)
	length of listMap[2] is 0 -> del listMap[2]
	cnt == lfuCnt == 2 -> lfuCnt = 3
	(5, 5).freq = 3
	pushRight (5, 5) to listMap[3]: 3: (0, 0) <-> (5, 5) <-> (0, 0)
return 5






'''



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)