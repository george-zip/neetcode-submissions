# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_node_count = 0
        def helper(root, parent_max):
            nonlocal good_node_count
            if not root:
                return
            if root.val >= parent_max:
                good_node_count += 1
            new_max_parent = max(root.val, parent_max)
            helper(root.left, new_max_parent)
            helper(root.right, new_max_parent)
        helper(root, float("-inf"))
        return good_node_count