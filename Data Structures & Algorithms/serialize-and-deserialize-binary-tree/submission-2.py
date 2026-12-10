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
        node_q = deque([root])
        while node_q:
            n = len(node_q)
            buffer.write("[")
            for i in range(n):
                node = node_q.popleft()
                if node:
                    buffer.write(str(node.val))
                    node_q.append(node.left)
                    node_q.append(node.right)
                else:
                    buffer.write("None")
                if i < n - 1:
                    buffer.write(",")
            buffer.write("]")
        return buffer.getvalue()

    @staticmethod
    def _get_next_level(data: str, i: int) -> tuple[list[int|None], int]:
        if i >= len(data):
            return None, i
        start = data.index("[", i)
        end = data.index("]", i)
        return eval(data[start:end + 1]), end + 1

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "[]":
            return None
        root_level, i = self._get_next_level(data, 0)
        root = TreeNode(root_level[0])
        node_q = deque([root])
        while node_q:
            children, i = self._get_next_level(data, i)
            n = len(node_q)
            print(f"{children=},{n=},{node_q[0].val=}")
            for j in range(n):
                parent = node_q.popleft()
                if parent:
                    if children[j * 2]:
                        parent.left = TreeNode(children[2 * j])
                        node_q.append(parent.left)
                    if children[j * 2 + 1]:
                        parent.right = TreeNode(children[2 * j + 1])
                        node_q.append(parent.right)
        return root

