# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def trees_match(t1, t2):
    nodes = [(t1, t2)]
    while nodes:
        n1, n2 = nodes.pop()
        if (n1 is None) != (n2 is None):
            return False
        if n1:
            if n1.val != n2.val:
                return False
            nodes.append((n1.left, n2.left))
            nodes.append((n1.right, n2.right))
    return True

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        nodes = [root]
        while nodes:
            node = nodes.pop()
            if node.val == subRoot.val:
                if trees_match(node, subRoot):
                    return True
            if node.left:
                nodes.append(node.left)
            if node.right:
                nodes.append(node.right)
        return False