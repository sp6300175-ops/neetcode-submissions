# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #a node is good if its value is greater than or equal to biggest.
        def dfs(node, biggest):
            if node is None:
                return 0

            count = 0
            if node.val >= biggest:
                count = 1

            biggest = max(biggest, node.val)

            left = dfs(node.left, biggest)
            right = dfs(node.right, biggest)

            return count + left + right

        return dfs(root, root.val)