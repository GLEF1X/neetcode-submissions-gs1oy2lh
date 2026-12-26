class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rowsNum, colNum = len(matrix), len(matrix[0])
        topPtr, leftPtr, rightPtr = 0, 0, colNum - 1
        arr = []

        while leftPtr <= rightPtr and topPtr <= rowsNum - topPtr - 1: 
            bottomPtr = rowsNum - topPtr - 1
            arr.extend([matrix[topPtr][i] for i in range(leftPtr, rightPtr)])
            arr.extend([matrix[i][rightPtr] for i in range(topPtr, bottomPtr + 1)]) # inclusive bottom pointer
            if bottomPtr != topPtr:
                arr.extend([matrix[bottomPtr][i] for i in range(rightPtr-1, leftPtr,-1)]) # inclsuive left ptr, exclusive right ptr
            if leftPtr < rightPtr:
                arr.extend([matrix[i][leftPtr] for i in range(bottomPtr, topPtr, -1)]) # bottom not inclusive, top exclusive
            topPtr += 1
            leftPtr += 1
            rightPtr -= 1

        return arr