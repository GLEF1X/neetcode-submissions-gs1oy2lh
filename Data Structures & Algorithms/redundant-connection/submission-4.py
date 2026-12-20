class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        p = {v: v for v in range(len(edges)+1)}

        def make_set(vertex):
            p[vertex] = vertex
        
        def union_sets(a, b):
            parentA = find_parent(a)
            parentB = find_parent(b)

            if parentA != parentB:
                p[parentB] = parentA
                return True
            
            return False

        def find_parent(vertex):
            if vertex == p[vertex]:
                return vertex
            
            p[vertex] = find_parent(p[vertex])
            return p[vertex]
        
        for source, dest in edges:
            if not union_sets(source, dest):
                return [source, dest]
        

