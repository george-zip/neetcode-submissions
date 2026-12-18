# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        node_min = min(p.val, q.val)
        node_max = max(p.val, q.val)
        stack = [root]
        while stack:
            node = stack.pop()
            if node_min <= node.val <= node_max:
                return node
            elif node.val < node_min:
                stack.append(node.right)
            else:
                stack.append(node.left)
        return root