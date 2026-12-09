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
        answer = []
        nodes = deque([root])
        while nodes:
            n = len(nodes)
            level = []
            for _ in range(n):
                node = nodes.popleft()
                if not node:
                    continue
                level.append(node.val)
                nodes.append(node.left)
                nodes.append(node.right)
            if level:
                answer.append(level)
        return answer
