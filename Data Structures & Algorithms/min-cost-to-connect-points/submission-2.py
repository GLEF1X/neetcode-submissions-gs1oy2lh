class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjList = {}

        # maybe sorting points and then doing edges point[i], point[i + 1] is better but 
        # idk
        for point in points:
            if tuple(point) not in adjList:
                adjList[tuple(point)] = []

            # we can do so because points are distinct
            for otherPoint in points:
                if otherPoint == point:
                    continue
                distance = abs(point[0] - otherPoint[0]) + abs(point[1] - otherPoint[1])
                adjList[tuple(point)].append((distance, tuple(otherPoint)))
        
        total_distance = 0
        verticesOfSpanningTree = set([list(adjList.keys())[0]])
        numOfPoints = len(adjList.keys())
        heap = []
        for vertex in verticesOfSpanningTree:
            for distance, neighborPoint in adjList[vertex]:
                if neighborPoint in verticesOfSpanningTree:
                    continue

                heapq.heappush(heap, (distance, neighborPoint))

        while len(verticesOfSpanningTree) < numOfPoints:
            smallestDistanceNeighborDistance, smallestDistanceNeighborPoint = heapq.heappop(heap)
            if smallestDistanceNeighborPoint in verticesOfSpanningTree:
                continue
            verticesOfSpanningTree.add(smallestDistanceNeighborPoint)


            for distance, neighborPoint in adjList[smallestDistanceNeighborPoint]:
                if neighborPoint in verticesOfSpanningTree:
                    continue

                heapq.heappush(heap, (distance, neighborPoint))
            total_distance += smallestDistanceNeighborDistance
        
        return total_distance
            
                


        
        