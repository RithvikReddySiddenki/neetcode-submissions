"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        sk = []
        visited = {}
        first = Node(node.val, [])
        visited[node] = first
        for n in node.neighbors:
            if n not in visited:
                sk.append(n)
                c = Node(n.val, [])
                visited[n] = c
            first.neighbors.append(visited[n])
        while len(sk) != 0:
            element = sk.pop()
            for n in element.neighbors:
                if n not in visited:
                    sk.append(n)
                    c = Node(n.val, [])
                    visited[n] = c
                visited[element].neighbors.append(visited[n])
        return first