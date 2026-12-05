# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def tree_depth_balanced(root):
    # return depth of root and whether it is balanced
    if not root:
        return 0, True
    l, bl = tree_depth_balanced(root.left)
    r, br = tree_depth_balanced(root.right)
    print(f"{root.val=},{l=},{r=},{bl=},{br=}")
    return 1 + max(l, r), (bl and br) and abs(l - r) < 2

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        _, balanced = tree_depth_balanced(root)
        return balanced