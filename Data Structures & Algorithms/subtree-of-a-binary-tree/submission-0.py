# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def checker(node_1, node_2):
            if node_1 is None and node_2 is None:
                return True
            
            if node_1 is None or node_2 is None:
                return False

            if node_1.val != node_2.val:
                return False
            return checker(node_1.left, node_2.left) and checker(node_1.right, node_2.right)

        def checker2(r_node, s_node):
            if r_node is None:
                return False
            if checker(r_node, s_node):
                return True

            
            return (checker2(r_node.left, s_node) or checker2(r_node.right, s_node))
        return checker2(root, subRoot)
            