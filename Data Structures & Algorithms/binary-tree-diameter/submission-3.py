# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0
        node_height = { None: 0 }
        node_stack = [(root, False)]
        while node_stack:
            node, visited = node_stack.pop()
            if not node:
                continue
            if visited:
                l = node_height[node.left]
                r = node_height[node.right]
                max_diameter = max(
                    max_diameter, 
                    l + r
                )
                node_height[node] = max(l, r) + 1
            else:
                node_stack.append((node, True))
                node_stack.append((node.left, False))
                node_stack.append((node.right, False))
        return max_diameter