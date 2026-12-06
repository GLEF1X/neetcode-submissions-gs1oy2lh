# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preOrderIdx = 0 # root
        indicies = {val: i for i, val in enumerate(inorder)}
        def dfs(left, right):
            nonlocal preOrderIdx
            if preOrderIdx >= len(preorder):
                return
            if left > right:
                return

            val = preorder[preOrderIdx]
            preOrderIdx += 1
            node = TreeNode(val)

            mid = indicies[val]
            node.left = dfs(left, mid-1)
            node.right = dfs(mid+1,right)

            return node
        
        return dfs(0, len(preorder) - 1)
        # [1, 2, 5, 3, 6, 4] - preorder
        # [5, 2, 1, 6, 3, 4] - inorder
 

