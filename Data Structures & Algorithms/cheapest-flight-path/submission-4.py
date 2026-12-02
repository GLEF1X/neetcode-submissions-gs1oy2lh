class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = defaultdict(list)

        for from_airport_id, to_airport_id, price in flights:
            adjList[from_airport_id].append((to_airport_id, price))

        minStops = {i: float("inf") for i in range(0, n)}
        minStops[src] = 0

        heap = [(0, -1, src)]
        while heap:
            price, numberOfStops, curr = heapq.heappop(heap)
            if curr == dst:
                return price
            if numberOfStops >= minStops[curr] or numberOfStops >= k:
                continue

            minStops[curr] = numberOfStops

            for edge in adjList[curr]:
                edgeDest, edgePrice = edge
                heapq.heappush(heap, (price + edgePrice, numberOfStops + 1, edgeDest))
        
        return -1
        
