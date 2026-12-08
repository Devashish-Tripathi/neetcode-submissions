# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root1:
            return root2
        if not root2:
            return root1
        stk = [(root1, root2)]
        while stk:
            n1, n2 = stk.pop()
            if not n1 or not n2:
                continue
            n1.val += n2.val
            if n1.left and n2.left:
                stk.append((n1.left, n2.left))
            elif not n1.left:
                n1.left = n2.left
            if n1.right and n2.right:
                stk.append((n1.right, n2.right))
            elif not n1.right:
                n1.right = n2.right
        
        return root1