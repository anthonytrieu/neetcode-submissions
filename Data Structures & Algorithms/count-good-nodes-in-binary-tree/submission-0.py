# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxTracker):
            count = 0
            # check empty
            if node is None:
                return 0

            # determine whether a node is good
            if node.val >= maxTracker:
                maxTracker = node.val # update maxTracker
                count = 1

            # visit children    
            left = dfs(node.left, maxTracker)
            right = dfs(node.right,maxTracker)

            return count + left + right
        numOfGoodNodes = dfs(root, root.val)
        return numOfGoodNodes





        # can dfs left and right
        # keep a max_tracker on each iteration for dfs
        # increment counter for each good node




        