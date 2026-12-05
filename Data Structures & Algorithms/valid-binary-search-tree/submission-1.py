from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        q = deque([(root, float("-inf"), float("inf"))])
        while q:
            node, parent_min, parent_max = q.popleft()
            if node.val <= parent_min or node.val >= parent_max:
                return False
            if node.left:
                q.append(
                    (node.left, parent_min, node.val)
                )
            if node.right:
                q.append(
                    (node.right, node.val, parent_max)
                )
        return True