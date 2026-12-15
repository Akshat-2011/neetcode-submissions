# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isSame(a,b):
            if not a and not b:
                return True
            if a and b and a.val == b.val:
                return isSame(a.left,b.left) and isSame(a.right,b.right)
            else:
                return False
        def dfs(root):
            if root is None:
                return False
            
            left = dfs(root.left)
            if left == True:
                return True
            right = dfs(root.right)
            if right == True:
                return True
            if root.val == subRoot.val:
                return isSame(root,subRoot)
            return left or right
        return dfs(root)
        