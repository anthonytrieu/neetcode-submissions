# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        # empty tree
        if not root:
            return []

        result = []
        # double ended queue with root appended
        queue = deque([root])

        while queue:
            level_size = len(queue)
            current_level = []

            for i in range(level_size):
                node = queue.popleft() # gets first element in queue
                current_level.append(node.val) # appends node to the queue

                # check left and right
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # appends all the nodes at curr level to result
            result.append(current_level)

        return result





        

        

        

        