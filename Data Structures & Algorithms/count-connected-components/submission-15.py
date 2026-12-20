class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)

        for source, dest in edges:
            adjList[source].append(dest)
            adjList[dest].append(source)
        
        visited = set()
        numOfConnected = 0

        for vertex in range(n):
            if vertex in visited:
                continue

            visited.add(vertex)
            numOfConnected += 1

            queue = deque(adjList[vertex])
            while queue:
                v = queue.pop()
                if v in visited:
                    continue

                visited.add(v)

                for neighbor in adjList[v]:
                    queue.append(neighbor)

        
        return numOfConnected
                

        
