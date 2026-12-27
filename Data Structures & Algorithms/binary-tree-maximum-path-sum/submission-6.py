# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_path = float("-inf")
        def helper(node):
            nonlocal max_path
            if not node:
                return 0
            l_sum = max(helper(node.left), 0)
            r_sum = max(helper(node.right), 0)
            max_path = max(
                max_path,
                node.val + l_sum + r_sum
            )
            return node.val + max(l_sum, r_sum)
        helper(root)
        return max_path
    