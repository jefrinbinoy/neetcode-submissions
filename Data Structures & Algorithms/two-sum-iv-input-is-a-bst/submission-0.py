# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.hmap = {}
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        if not root: 
            return False
        complement = k - root.val 
        if(complement in self.hmap): 
            return True
        self.hmap[root.val] = True
        if root.left and self.findTarget(root.left,k):
            return True
        if root.right and self.findTarget(root.right,k):
            return True
        return False