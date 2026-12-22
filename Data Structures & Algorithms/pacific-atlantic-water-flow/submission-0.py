class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        result = []

        def inner(r, c):
            visited = set()
            hasVisitedAtlantic, hasVisitedPacific = False, False
            m, n = len(heights), len(heights[r])

            queue = deque([(r, c)])

            while queue:
                r, c = queue.popleft()
                if (r, c) in visited:
                    continue
                visited.add((r, c))

                currHeight = heights[r][c]

                # validate r,c
                if r == 0 or c == 0:
                    hasVisitedPacific = True
                if r == m - 1 or c == n - 1:
                    hasVisitedAtlantic = True
                
                if hasVisitedPacific and hasVisitedAtlantic:
                    return True
                
                for neighborRowIdx, neighborColIdx in (
                    (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)
                ):
                    if not (0 <= neighborRowIdx < m) or not (0 <= neighborColIdx < n):
                        continue
                    
                    if heights[neighborRowIdx][neighborColIdx] > currHeight:
                        continue
                    
                    queue.append((neighborRowIdx, neighborColIdx))
            
            return False

            

        for r in range(len(heights)):
            for c in range(len(heights[r])):
                if inner(r, c):
                    result.append([r, c])
        
        return result