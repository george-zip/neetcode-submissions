# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_path_sum = root.val
        def traverse(root):
            nonlocal max_path_sum
            if not root:
                return 0
            l_sum = max(traverse(root.left), 0)
            r_sum = max(traverse(root.right), 0)
            max_path_sum = max(
                max_path_sum,
                root.val + l_sum + r_sum
            )
            return root.val + max(l_sum, r_sum)
        traverse(root)
        return max_path_sum