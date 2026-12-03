class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        if len(heights) == 1 and len(heights[0]) == 1:
            return 0

        heap = [(heights[0][0], 0, 0, 0)]
        shortestEfforts = {(rowIdx, colIdx): float("inf") for rowIdx in range(len(heights)) for colIdx in range(len(heights[rowIdx]))}
        visited = set()

        while heap:
            effort, maxEffort, row, col = heapq.heappop(heap)

            visited.add((row, col))

            if maxEffort >= shortestEfforts[(row, col)]:
                continue
            shortestEfforts[(row, col)] = maxEffort

            if row == len(heights) - 1 and col == len(heights[row]) - 1:
                return maxEffort

            for neighborRowIdx, neighborColIdx in ((row + 1, col), (row, col + 1), (row - 1, col), (row, col - 1)):
                if neighborRowIdx < 0 or neighborRowIdx >= len(heights):
                    continue
                if neighborColIdx < 0 or neighborColIdx >= len(heights[neighborRowIdx]):
                    continue
                if (neighborRowIdx, neighborColIdx) in visited:
                    continue
                currEffort = abs(heights[neighborRowIdx][neighborColIdx] - heights[row][col])
                heapq.heappush(heap, (currEffort, max(currEffort, maxEffort), neighborRowIdx, neighborColIdx))




