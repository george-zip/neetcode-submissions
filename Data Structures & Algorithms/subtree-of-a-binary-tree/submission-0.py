# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def equal_trees(t1, t2):
    node_stack = [(t1, t2)]
    while node_stack:
        node1, node2 = node_stack.pop()
        if (node1 is None) != (node2 is None):
            return False
        if node1 and node2:
            if node1.val != node2.val:
                return False
            node_stack.append((node1.left, node2.left))
            node_stack.append((node1.right, node2.right))
    return True

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        node_stack = [root]
        while node_stack:
            node = node_stack.pop()
            if node:
                if node.val == subRoot.val:
                    if equal_trees(node, subRoot):
                        return True
                node_stack.append(node.left)
                node_stack.append(node.right)
        return False
        