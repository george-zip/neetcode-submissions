# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0
        def height(root):
            nonlocal max_diameter
            if not root:
                return 0
            left_height = height(root.left)
            right_height = height(root.right)
            print("x" * 10)
            # print(f"Before: {root.val=},{left_height=},{right_height=},{max_diameter=}")
            max_diameter = max(
                max_diameter,
                left_height + right_height 
            )
            # print(f"After: {root.val=},{left_height=},{right_height=},{max_diameter=}")
            return max(
                left_height,
                right_height
            ) + 1
        _ = height(root)
        return max_diameter

