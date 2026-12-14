# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        def traverse(root):
            # return height and whether subtree is balanced
            if not root:
                return 0, True
            l_height, l_b = traverse(root.left)
            r_height, r_b = traverse(root.right)
            height = max(l_height, r_height) + 1
            balanced = l_b and r_b and abs(l_height - r_height) <= 1
            return height, balanced
        _, balanced = traverse(root)
        return balanced