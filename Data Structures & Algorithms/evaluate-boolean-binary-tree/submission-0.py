# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        nvalue = root.val
        if not root.left and not root.right:
            return True if nvalue == 1 else False
        lvalue = self.evaluateTree(root.left)
        rvalue = self.evaluateTree(root.right)
        if nvalue == 2:
            return lvalue | rvalue
        else:
            return lvalue & rvalue