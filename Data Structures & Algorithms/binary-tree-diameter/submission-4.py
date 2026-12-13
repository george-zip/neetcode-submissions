# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0
        def measure_diameter(root):
            nonlocal max_diameter
            if not root:
                return 0
            ld = measure_diameter(root.left)
            rd = measure_diameter(root.right)
            max_diameter = max(
                max_diameter,
                ld + rd
            )
            return max(ld, rd) + 1
        measure_diameter(root)
        return max_diameter