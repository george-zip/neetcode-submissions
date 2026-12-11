from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        answer = []
        node_q = deque([root])
        while node_q:
            n = len(node_q)
            for i in range(n):
                node = node_q.popleft()
                if i == n - 1:
                    answer.append(node.val)
                if node.left:
                    node_q.append(node.left)
                if node.right:
                    node_q.append(node.right)
        return answer