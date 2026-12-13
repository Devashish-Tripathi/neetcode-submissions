# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        ans = [0]
        def preorder(node, ans):
            if not node:
                return
            if low <= node.val <= high:
                ans[0] += node.val
            preorder(node.left, ans)
            preorder(node.right, ans)
            return
        preorder(root, ans)
        return ans[0]
