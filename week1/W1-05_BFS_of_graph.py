class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        
        from collections import deque 
        V = len(adj)
        visited = [False]*V
        q = deque()
        
        visited[0] = True
        q.append(0)
        sol = []
        
        while q:
            node = q.popleft()
            sol.append(node)
            
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    visited[neighbour] = True
                    q.append(neighbour)
        return sol
