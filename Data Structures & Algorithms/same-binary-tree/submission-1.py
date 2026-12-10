# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
       # check if both are null
        if not p and not q:
            return True
       # check if nodes are same and vals are same     
        if p and q and p.val == q.val: 
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right,q.right)
        else:
            return False








        # first attempt
        # def dfs(p,q):
        #     # if root is null
        #     if p and q is None: 
        #         return 0
        #     left = dfs(p.left, q.left)
        #     if p.val != q.val: return False

        #     right = dfs(p.right, q.right)
        #     if p != q: return False

        #     return True

        # result = dfs(p,q)
        # return result
        







        