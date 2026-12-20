class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        p = {}

        def make_set(vertex):
            p[vertex] = vertex
        
        def union_sets(a, b):
            parentA = find_parent(a)
            parentB = find_parent(b)

            if parentA != parentB:
                p[parentB] = parentA
        
        def find_parent(vertex):
            if vertex == p.get(vertex):
                return vertex

            p[vertex] = find_parent(p[vertex])
            return p[vertex]
        
        for v in range(n):
            make_set(v)

        for source, dest in edges:
            union_sets(source, dest)
        
        parents = set()

        for v in range(n):
            parents.add(find_parent(v))
        
        return len(parents)
        
