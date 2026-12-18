# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def rightSideView(self, root):
        if root is None:
            return []

        queue = [root]
        res = []

        while queue:
            n = len(queue)

            for i in range(n):
                cur = queue.pop(0)

                if cur.left:
                    queue.append(cur.left)

                if cur.right:
                    queue.append(cur.right)

                if i == n - 1:
                    res.append(cur.val)

        return res