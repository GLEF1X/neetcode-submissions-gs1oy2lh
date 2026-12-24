class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for c in range(n):
            L, R = 0, n - 1
            while L < R:
                matrix[L][c], matrix[R][c] = matrix[R][c], matrix[L][c]
                L += 1
                R -= 1

        for r in range(n):
            for c in range(r+1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]