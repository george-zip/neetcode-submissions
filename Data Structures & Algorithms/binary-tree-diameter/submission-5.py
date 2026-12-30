# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        longest_path = 0
        def helper(node):
            nonlocal longest_path
            if not node:
                return 0
            lpath = helper(node.left)
            rpath = helper(node.right)
            longest_path = max(
                longest_path,
                lpath + rpath 
            )
            return max(
                lpath,
                rpath
            ) + 1
        helper(root)
        return longest_path
