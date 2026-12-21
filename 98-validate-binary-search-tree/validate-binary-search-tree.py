# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        # isme recusrively check the values of left anf right:
        if not root:
            return
        MIN=float("-inf")
        MAX=float("inf")
        def checks(MIN,root,MAX):
            if not root:
                return True
            if not (MIN<root.val<MAX):
                return False
            l=checks(MIN,root.left,root.val)
            r=checks(root.val,root.right,MAX)
            if l and r:
                return True
            else:
                return False
        return checks(MIN,root,MAX)
