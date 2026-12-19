# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # depth=0
        # queue=deque([root])
        # while queue:
        #     node=queue.popleft()
        #     depth+=1
        #     if node.left:
        #         queue.append(node.left)
        #     if node.right:
        #         queue.append(node.right)
        # return depth

        if not root:
            return 0
        left=self.maxDepth(root.left)
        right=self.maxDepth(root.right)

        return 1+max(left,right)
        
        