from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def get_nodes_by_level(root):
    node_levels = []
    current_level = []
    current_level_num = 1
    nodes = deque([(root, current_level_num)])
    while nodes:
        # print(nodes)
        node, level = nodes.popleft()
        if level != current_level_num:
            node_levels.append(current_level)
            current_level = []
            current_level_num = level
        current_level.append(node.val)
        if node.left:
            nodes.append((node.left, current_level_num + 1))
        if node.right:
            nodes.append((node.right, current_level_num + 1))
    node_levels.append(current_level)
    return node_levels

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        levels = get_nodes_by_level(root)
        return [l[-1] for l in levels]            