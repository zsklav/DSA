class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        maxiarea=0
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(u,v):
            area=1
            visited[u][v]=True
            for dx,dy in directions:
                nx=dx+u
                ny=dy+v
                if 0<=nx<n and 0<=ny<m and grid[nx][ny]==1 and not visited[nx][ny]:
                    area+=dfs(nx,ny)
            return area
            
        n=len(grid)
        m=len(grid[0])
        visited=[[False]*m for i in range(n)]
        for i in range(n):
            for j in range(m):
                if not visited[i][j] and grid[i][j]==1:
                    maxiarea=max(maxiarea,dfs(i,j))
        return maxiarea
        