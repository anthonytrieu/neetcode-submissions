# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(root):
            # if root is null
            if not root: 
                return [True, 0]
            
            left = dfs(root.left)
            right = dfs(root.right)

            # from the root node is it balanced?
            # balance = abs(left[1] - right[1]) <= 1
            # also left and right subtree balanced? 
            balance = (left[0] and right[0] and 
                        abs(left[1] - right[1]) <=1)
            # Return: is this tree balanced, height of tree            
            return [balance, 1 + max(left[1], right[1])]

        return dfs(root)[0]















        # first attempt:
        # compare left side and right side with dfs

        # if l or r > 1 then return false
        # res = 0
        
        # def dfs(root):
        #     nonlocal res
        #     if root is None:
        #         return 0
        #     leftHeight = dfs(root.left)
        #     rightHeight = dfs(root.right)
        #     res = abs(leftHeight - rightHeight)
        #     return res

        # if res > 1:
        #     return False
        # else: # res <= 1
        #     return True






        