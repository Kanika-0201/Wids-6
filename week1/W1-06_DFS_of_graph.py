class Solution:
    def dfs(self, adj: list[list[int]]) -> list[int]:
        # code here
     V = len(adj)
     visited = [False]*V
     sol = []
        
     def df(adj,node,visited):
        visited[node] = True
        sol.append(node)
        
        for neighbour in adj[node]:
            if not visited[neighbour]:
               df(adj,neighbour,visited)
    
     df(adj,0,visited)
     return sol
