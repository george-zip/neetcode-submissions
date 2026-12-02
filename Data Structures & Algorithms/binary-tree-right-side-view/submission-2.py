from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def get_right_side(root):
    right_side_nodes = []
    nodes = deque([root])
    while nodes:
        n = len(nodes)
        for i in range(n):
            node = nodes.popleft()
            if node.left:
                nodes.append(node.left)
            if node.right:
                nodes.append(node.right)
            if i == n - 1:
                right_side_nodes.append(node.val)
    return right_side_nodes

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        return get_right_side(root)