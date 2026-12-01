class ListNode:

    # O(1) - time
    def __init__(self, val, prev = None, next = None):
        self.val = val
        self.prev = prev
        self.next = next

class BrowserHistory:

    # O(1) - time
    def __init__(self, homepage: str):
        self.cur = ListNode(homepage)

    # O(1) - time
    def visit(self, url: str) -> None:
        self.cur.next = ListNode(url, self.cur)
        self.cur = self.cur.next

    # O(min(n, s)) - time, where n is the total number of nodes and s is number of steps
    def back(self, steps: int) -> str:
        
        while self.cur.prev and steps > 0:
            self.cur = self.cur.prev
            steps -= 1

        return self.cur.val

    # O(min(n, s)) - time, where n is the total number of nodes and s is number of steps
    def forward(self, steps: int) -> str:

        while self.cur.next and steps > 0:
            self.cur = self.cur.next
            steps -= 1

        return self.cur.val

# Time Complexity: forward, back: O(min(n, s)). Rest is: O(1)
# Space Complexity: O(m * n), where n is the total number of nodes and m is the length of the longest url stored in a node
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)


'''

Test:

BrowserHisroy(a):
cur = a
none <- a -> none

back(1):
return a

forward(1):
return a

visit(b):
none <- a <-> b -> none
cur = b

visit(c):
none <- a <-> b <-> c -> none
cur = c

visit(d):
none <- a <-> b <-> c <-> d -> none
cur = d

back(1):
while:
cur = c
steps = 0

return c

back(2):
while:

1st iteration
cur = b
steps = 1

2nd iteariton
cur = a
steps = 0

return a

visit(e)
none <- a <-> e -> none
cur = e

back(2)
while:

1st iteration
cur = a
steps = 1

return a

visit(f):
none <- a <-> f -> none
cur = f

back(1)
while:

1st iteration
cur = a
steps = 0

return a

forward(1)
while:

1st iteration
cur = f
steps = 0

return f

forward(1):

return f

'''
