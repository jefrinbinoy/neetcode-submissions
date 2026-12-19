# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        minv = float("-inf")
        maxv = float("inf")
        def helper(root,minv,maxv): 
            if not root: 
                return maxv-minv
            lmin = helper(root.left,minv,root.val)
            rmin = helper(root.right,root.val,maxv)
            return min(lmin,rmin)
        return helper(root,minv,maxv)
        