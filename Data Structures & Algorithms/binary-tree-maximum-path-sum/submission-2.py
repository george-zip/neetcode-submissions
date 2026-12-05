# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = float("-inf")
        def subtree_max(root):
            # calculate sub-tree total, pruning branches with negative sums
            # update max_sum
            nonlocal max_sum
            if not root:
                return 0
            else:
                l_sum = subtree_max(root.left)
                r_sum = subtree_max(root.right)
                # total = root.val + max(l_sum, r_sum, 0)
                sub_tree_total = root.val + max(l_sum, 0) + max(r_sum, 0)
                through_total = root.val + max(l_sum, r_sum, 0)
                # print(f"{max_sum=}")
                max_sum = max(max_sum, sub_tree_total, through_total)
                # print(f"{root.val=},{l_sum=},{r_sum=},{sub_tree_total=},{through_total=},{max_sum=}")
                return through_total
        subtree_max(root)
        return max_sum