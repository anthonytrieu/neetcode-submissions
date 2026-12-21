# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        curr = root

        while curr:
            # move left
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # move right
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            else:
                return curr
            










        # if not root and not p and not q:
        #     return None

        # if (max(p.val, q.val) < root.val):
        #     return self.lowestCommonAncestor(root.left, p, q)
        
        # elif (min(p.val, q.val) > root.val):
        #     return self.lowestCommonAncestor(root.right,p , q)
        # else:
        #     return root
        
    


        # if the tree splits off, then the root is the lca
        # p or q can be lca
        # 
        


        
        