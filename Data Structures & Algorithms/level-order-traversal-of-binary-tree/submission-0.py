from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        output = []
        current_level = 1
        nodes_in_level = []
        nodes = deque([(root, current_level)])
        while nodes:
            node, level = nodes.popleft()
            if level != current_level:
                output.append(nodes_in_level)
                current_level = level
                nodes_in_level = []
            nodes_in_level.append(node.val)
            if node.left:
                nodes.append((node.left, current_level + 1))
            if node.right:
                nodes.append((node.right, current_level + 1))
        output.append(nodes_in_level)
        return output