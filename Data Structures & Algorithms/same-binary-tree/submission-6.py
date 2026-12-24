# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Initial Idea: BFS
        
        # queue1 = deque([p])
        # queue2 = deque([q])

        # while queue1 and queue2 :
        #     node1 = queue1.popleft()
        #     node2 = queue2.popleft()

        #     if not node1 and not node2 :
        #         continue
        #     elif not node1 or not node2 :
        #         return False
        #     elif node1.val != node2.val :
        #         return False
            
        #     queue1.append(node1.left)
        #     queue1.append(node1.right)

        #     queue2.append(node2.left)
        #     queue2.append(node2.right)
        
        # return True

        # After Watching DFS Solution:

        # Base Cases
        if not p and not q :
            return True
        elif not p or not q :
            return False
        elif p.val != q.val :
            return False
        
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        return (left and right)
