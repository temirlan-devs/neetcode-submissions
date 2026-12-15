# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists:
            return None

        # Time Complexity: O(n * logk)
        # While loop below runs for O(logk) times as each time length of lists halves. k is the number of lists
        while len(lists) > 1:
            # At the peak list below holds k / 2 references to existing list, so space is O(k)
            mergedLists = []
            # one round: (number of pairs) × (nodes per pair) = n
            # round 1 while loop: k/2 pairs × 2n/k nodes = n; round 2 while loop: k/4 × 4n/k = n; ... → O(n) per while round
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                mergedList = self.merge(l1, l2)
                mergedLists.append(mergedList)
            lists = mergedLists

        return lists[0]

    def merge(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode(0)
        tail = dummy

        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        tail.next = l1 or l2

        return dummy.next

# Time Complexity: O(n * logk)
# Space Complexity: O(k)

        

'''

Test

Case 1:
5 -> 6 	1 -> 2 	3 -> 4 	7 -> 8

while

while 1st iteration
len = 4

for
for 1st iteration
l1 = 5 -> 6
l2 = 1 -> 2
mergedList = 1 -> 2 -> 5 -> 6
mergedLists: 1 -> 2 -> 5 -> 6

for 2nd iteration
l1 = 3 -> 4
l2 = 7 -> 8
mergedList = 3 -> 4 -> 7 -> 8
mergedLists: 1 -> 2 -> 5 -> 6, 3 -> 4 -> 7 -> 8

list = 1 -> 2 -> 5 -> 6, 3 -> 4 -> 7 -> 8

while 2nd iteration
len = 2

for
for 1st iteration
l1 = 1 -> 2 -> 5 -> 6
l2 = 3 -> 4 -> 7 -> 8
mergeList = 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8
mergedLists: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8

list = 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8


while 3rd iteration
len = 1 -> stop

return list[0]: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8


Case 2:
1 -> 2   3 -> 4   5 -> 6

while

while 1st iteartion
len = 3

for
for 1st iteration
l1 = 1 -> 2
l2 = 3 -> 4
mergedList = 1 -> 2 -> 3 -> 4
mergedLists: 1 -> 2 -> 3 -> 4

for
for 2nd iteration
l1 = 5 -> 6
l2 = None
mergedList =  5 -> 6
mergedLists: 1 -> 2 -> 3 -> 4, 5 -> 6

list = 1 -> 2 -> 3 -> 4, 5 -> 6

while 2nd iteration
len = 2

for 
for 1st iteration
l1 = 1 -> 2 -> 3 -> 4
l2 = 5 -> 6
mergedList = 1 -> 2 -> 3 -> 4 -> 5 -> 6
mergedLists: 1 -> 2 -> 3 -> 4 -> 5 -> 6

list = 1 -> 2 -> 3 -> 4 -> 5 -> 6



return lists[0]: 1 -> 2 -> 3 -> 4 -> 5 -> 6

Case 3:
[]

return None

Case 4:
[[]]

while skip
return list[0] -> []






'''