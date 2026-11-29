# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(root: TreeNode | None) -> tuple[int, bool]:
            # return height of node and whether it is balanced
            if not root:
                return 0, True
            l, bl = height(root.left)
            r, br = height(root.right)
            balanced = all([
                bl,
                br,
                abs(l - r) <= 1
            ])
            return max(l, r) + 1, balanced
        _, balanced = height(root)
        return balanced