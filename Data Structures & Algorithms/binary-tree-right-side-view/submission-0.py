# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # empty tree
        if not root:
            return []

        result = []

        # double ended queue with root as a start
        queue = deque([root])

        while queue:
            level_size = len(queue)
            current_level = []

            for i in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)

                # check left and right
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(current_level[-1])

        return result


        # we use BFS 
        # use the last element on the current_level
        # put that into an array 
        