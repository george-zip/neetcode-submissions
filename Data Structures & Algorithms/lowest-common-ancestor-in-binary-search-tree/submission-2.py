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
        node_stack = [root]
        while node_stack:
            node = node_stack.pop()
            if lo <= node.val <= hi:
                return node
            elif node.val > hi:
                node_stack.append(node.left)
            else:
                node_stack.append(node.right)
        return root