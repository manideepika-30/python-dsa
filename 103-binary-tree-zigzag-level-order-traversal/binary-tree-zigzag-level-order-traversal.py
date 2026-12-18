# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def zigzagLevelOrder(self, root):
        if root is None:
            return []

        queue = [root]
        res = []
        count = 0

        while queue:
            level = []

            for i in range(len(queue)):
                cur = queue.pop(0)

                if count % 2 == 0:
                    level.append(cur.val)
                else:
                    level.insert(0, cur.val)

                if cur.left:
                    queue.append(cur.left)

                if cur.right:
                    queue.append(cur.right)

            res.append(level)
            count += 1

        return res