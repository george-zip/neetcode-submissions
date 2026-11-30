# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        nodes = [(p, q)]
        while nodes:
            a, b = nodes.pop()
            if (a is None) != (b is None):
                return False
            if a:
                if a.val != b.val:
                    return False
                nodes.append((a.left, b.left))
                nodes.append((a.right, b.right))
        return True