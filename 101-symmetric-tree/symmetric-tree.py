# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        
        def sys(l,r):

            if not l and not r :
                return True
            if not l or not r:
                return False
            if l.val != r.val:
                return False
            
            return sys(l.left,r.right) and sys(l.right,r.left)
        
        if root == None:
            return True
        
        return sys(root.left,root.right)