"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head == None:
            return None
        h = {}
        cur = head
        while cur != None:
            n = Node(cur.val)
            h[cur] = n
            cur = cur.next
        cur = head
        while cur != None:
            if cur.next != None:
                h[cur].next = h[cur.next]
            if cur.random != None:
                h[cur].random = h[cur.random]
            cur = cur.next
        return h[head]


        