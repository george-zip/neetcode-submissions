# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = [(float("-inf"), root, float("inf"))]
        while stack:
            min_val, node, max_val = stack.pop()
            if not node:
                continue
            if min_val < node.val < max_val:
                stack.append((min_val, node.left, node.val))
                stack.append((node.val, node.right, max_val))
            else:
                return False
        return True