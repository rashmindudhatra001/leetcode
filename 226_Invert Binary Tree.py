# Given the root of a binary tree, invert the tree, and return its root.
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root):
        if not root:
            return None

        q = deque([root])

        while q:
            node = q.popleft()
            # swap children
            node.left, node.right = node.right, node.left

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        return root

# Function to print tree (level-order)
def printTree(root):
    if not root:
        return []
    q = deque([root])
    result = []
    while q:
        node = q.popleft()
        if node:
            result.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            result.append(None)
    return result

# --------------------------
# RUN THE CODE BELOW
# --------------------------

# Create example tree
#       4
#     /   \
#    2     7
#   / \   / \
#  1   3 6   9

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

obj = Solution()
new_root = obj.invertTree(root)

print("Inverted Tree (Level Order):", printTree(new_root))
