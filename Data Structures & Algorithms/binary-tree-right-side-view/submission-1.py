from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def get_right_side(root):
    node_levels = []
    current_level = []
    current_level_num = 1
    nodes = deque([(root, current_level_num)])
    while nodes:
        node, level = nodes.popleft()
        if level != current_level_num:
            node_levels.append(current_level[-1])
            current_level = []
            current_level_num = level
        current_level.append(node.val)
        if node.left:
            nodes.append((node.left, current_level_num + 1))
        if node.right:
            nodes.append((node.right, current_level_num + 1))
    node_levels.append(current_level[-1])
    return node_levels

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        return get_right_side(root)