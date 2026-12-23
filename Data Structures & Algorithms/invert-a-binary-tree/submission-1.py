# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # Initial Traversal Idea: BFS
        # if not root :
        #     return None
        
        # result = []
        # queue = deque([root])

        # while queue :
        #     size = len(queue)
        #     for _ in range(size) :
        #         node = queue.popleft()
        #         node.left, node.right = node.right, node.left

        #         if node.left : 
        #             queue.append(node.left)
        #         if node.right :
        #             queue.append(node.right)
            
        # return root

        # DFS Solution:
        if root is None :
            return root

        # node.left, node.right = node.right, node.left
        # More Manual Swap
        temp = root.left
        root.left = root.right
        root.right = temp

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root