# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p == None and q == None:
            return 1
        if (p != None and q == None) or (p == None and q != None):
            return -1
        left = self.helper(p.left, q.left)
        right = self.helper(p.right, q.right)
        if left == -1 or right == -1:
            return -1
        if p.val != q.val:
            return -1
        return 1
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.helper(p, q) == 1

        