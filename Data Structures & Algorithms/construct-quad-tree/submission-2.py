"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        # x = 1
        # 1 1
        # 1 1

        # x = 2, n = 2^2 = 4, 4x4
        # 1 1 1 1
        # 1 1 1 1
        # 1 1 1 1
        # 1 1 1 1
        
        def recurse(rowStart, colStart, rowEnd, colEnd):
            print(rowStart, rowEnd, colStart, colEnd)

            allZeroes = False
            allOnes = False
            for i in range(rowStart, rowEnd+1):
                for j in range(colStart, colEnd+1):
                    if grid[i][j] == 1:
                        allOnes = True
                    else:
                        allZeroes = True
            
            isLeaf = True
            if allZeroes == allOnes:
                # non homogeneous, mixed 1's and 0's
                isLeaf = False
        
            
            node = Node(val=False)
            node.isLeaf = isLeaf
            
            if isLeaf:
                node.val = True if allOnes else False
            else:
                colMid = ((colStart + colEnd) // 2)
                rowMid = ((rowStart + rowEnd) // 2)
                node.topLeft = recurse(rowStart, colStart, rowMid, colMid)
                node.topRight = recurse(rowStart, colMid+1, rowMid, colEnd)
                node.bottomLeft = recurse(rowMid+1, colStart, rowEnd, colMid)
                node.bottomRight = recurse(rowMid+1, colMid+1, rowEnd, colEnd)
            
            return node
        
        return recurse(0, 0, len(grid) - 1, len(grid[0]) - 1)
                

                        





            

