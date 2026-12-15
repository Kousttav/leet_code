
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        def dfs(i, j):
            land[i][j] = 0

            r2 = i
            c2 = j

            for a, b in directions:
                ni = i + a
                nj = j + b

                if (0 <= ni < m and 0 <= nj < n
                    and land[ni][nj] == 1):

                    nr, nc = dfs(ni, nj)
                    r2 = max(r2, nr)
                    c2 = max(c2, nc)

            return r2, c2

        m = len(land)
        n = len(land[0])

        result = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:
                    r1 = i
                    c1 = j

                    r2, c2 = dfs(i, j)

                    result.append([r1, c1, r2, c2])

        return result
