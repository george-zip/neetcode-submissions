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
        node_queue = deque([root])
        serialized_nodes = []
        while node_queue:
            n = len(node_queue)
            for i in range(n):
                node = node_queue.popleft()
                if node:
                    serialized_nodes.append(str(node.val))
                    node_queue.append(node.left)
                    node_queue.append(node.right)
                else:
                    serialized_nodes.append("None")
        while serialized_nodes and serialized_nodes[-1] == "None":
            serialized_nodes.pop()
        return "[" + ",".join(serialized_nodes) + "]"

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(data)
        if data == "[]":
            return None
        nodes = eval(data)
        head = TreeNode(nodes[0])
        node_queue = deque([head])
        i = 1
        while node_queue and i < len(nodes):
            node = node_queue.popleft()
            if nodes[i] is not None:
                node.left = TreeNode(nodes[i])
                node_queue.append(node.left)
            i += 1
            if i < len(nodes):
                if nodes[i] is not None:
                    node.right = TreeNode(nodes[i])
                    node_queue.append(node.right)
                i += 1
        return head

                    
