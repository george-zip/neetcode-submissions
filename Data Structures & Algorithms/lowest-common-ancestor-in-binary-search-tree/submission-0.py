# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lo = min(p.val, q.val)
        hi = max(p.val, q.val)
        stack = [root]
        while stack:
            node = stack.pop()
            if lo <= node.val <= hi:
                return node
            elif node.val > hi:
                stack.append(node.left)
            else:
                stack.append(node.right)
        return root