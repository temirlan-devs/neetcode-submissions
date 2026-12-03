class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToNew = {None: None}

        # make a copy of each node
        old = head
        # O(n), where n is the number of nodes - time
        while old:
            copy = Node(old.val)
            oldToNew[old] = copy
            old = old.next

        # link copied nodes (next, random)
        # old.next and old.random are nodes (or None), not numbers.
        # A node holds val (the number), next and random.
        # The index only appears in LeetCode's text format: [val, random_index].
        old = head
        # O(n) - time
        while old:
            copy = oldToNew[old]
            copy.next = oldToNew[old.next]
            copy.random = oldToNew[old.random]
            old = old.next

        return oldToNew[head]

# Time Complexity: O(n)
# Space Complexity:
# Total: O(n) for dict + O(n) for creating n new node -> O(n).
# Auxiliary: O(n) for dict -> O(n)

'''

Test

Case 1:
[]

return None

Case 2:
[[1, None]]; 1 -> None
oldToCopy: 1: 1'

old = 1
while old

1st iteration
copy = 1'
oldToCopy: 1: 1'
old = None

old = 1
while old

1st iteration
copy = 1'
1' -> None
1'.random = None
old = None

return 1'

Case 3:
[ [1, 1], [2, 0] ]; 1 -> 2

oldToCopy: 1: 1', 2: 2'
old = 1
while old

1st iteration
copy = 1'
oldToCopy: 1: 1'
old = 2

2nd iteration
copy = 2'
oldToCopy: 1: 1', 2: 2'
old = None

old = 1
while old

1st iteration
copy = 1'
1'.next = 2'
1'.random = 2'
old = 2

2nd iteration
copy = 2'
2'.next = None
2'random = 1'
old = None

return 1'







'''