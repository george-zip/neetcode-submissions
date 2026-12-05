# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes = 0
        node_stack = [(root, float("-inf"))]
        while node_stack:
            node, path_max = node_stack.pop()
            if node.val >= path_max:
                good_nodes += 1
                path_max = max(path_max, node.val)
            if node.left:
                node_stack.append((node.left, path_max))
            if node.right:
                node_stack.append((node.right, path_max))
        return good_nodes