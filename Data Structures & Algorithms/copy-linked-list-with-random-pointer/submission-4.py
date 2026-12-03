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
# Space Complexity: O(n). We created n new nodes