# Given the root of a binary tree, check whether it is a mirror of itself (i.e., symmetric around its center).




# Tree Node Definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Solution Class
class Solution:
    def isSymmetric(self, root):
        def isMirror(a, b):
            if not a and not b:
                return True
            if not a or not b:
                return False

            return (a.val == b.val and
                    isMirror(a.left, b.right) and
                    isMirror(a.right, b.left))

        return isMirror(root.left, root.right)



# Build Example Tree

# Symmetric Tree:
#        1
#      /   \
#     2     2
#    / \   / \
#   3  4  4   3

root = TreeNode(1)
root.left = TreeNode(2, TreeNode(3), TreeNode(4))
root.right = TreeNode(2, TreeNode(4), TreeNode(3))

# Run Program
# 
obj = Solution()
print(obj.isSymmetric(root))   # Output: True
