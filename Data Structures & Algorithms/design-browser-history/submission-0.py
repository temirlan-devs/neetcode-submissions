class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        homepagenode = ListNode(homepage)

        self.head.next = homepagenode
        homepagenode.prev = self.head
        homepagenode.next = self.tail
        self.tail.prev = homepagenode

        self.currentpage = homepagenode

    def visit(self, url: str) -> None:
        
        node, prv, nxt = ListNode(url), self.currentpage, self.tail

        prv.next = node
        node.prev = prv
        node.next = nxt
        nxt.prev = node

        self.currentpage = node

        

    def back(self, steps: int) -> str:

        while self.currentpage.prev != self.head and steps > 0:
            self.currentpage = self.currentpage.prev
            steps -= 1

        return self.currentpage.val

    def forward(self, steps: int) -> str:
        
        while self.currentpage.next != self.tail and steps > 0:
            self.currentpage = self.currentpage.next
            steps -= 1

        return self.currentpage.val



# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)