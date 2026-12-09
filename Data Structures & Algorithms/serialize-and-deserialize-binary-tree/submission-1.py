import io
from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "[]"
        buffer = io.StringIO()
        node_queue = deque([root])
        while node_queue:
            buffer.write("[")
            n = len(node_queue)
            for i in range(n):
                node = node_queue.popleft()
                if node:
                    buffer.write(str(node.val))
                    node_queue.append(node.left)
                    node_queue.append(node.right)
                else:
                    buffer.write("None")
                if i < n - 1:
                    buffer.write(",")
            buffer.write("]")
        return buffer.getvalue()

    @staticmethod
    def _get_next_level(s, i):
        if i >= len(s):
            return None, i
        start = s.index("[", i)
        end = s.index("]", i)
        return eval(s[start:end+1]), end + 1

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "[]":
            return None
        root_level, i = self._get_next_level(data, 0)
        root_node = TreeNode(root_level[0])
        parents = deque([root_node])
        while parents:
            n = len(parents)
            children, i = self._get_next_level(data, i)
            for j in range(n):
                parent = parents.popleft()
                if children[j * 2]:
                    child = TreeNode(children[j * 2])
                    parents.append(child)
                    parent.left = child
                if children[j * 2 + 1]:
                    child = TreeNode(children[j * 2 + 1])
                    parents.append(child)
                    parent.right = child
        return root_node