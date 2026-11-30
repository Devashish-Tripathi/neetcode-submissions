class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        m, n = len(img), len(img[0])
        newImg = [[0 for _ in range(n)] for _ in range(m)]
        nbrs = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, 1), (-1, -1), (1, 1), (1, -1)]
        for i in range(m):
            for j in range(n):
                ct = 1
                s = img[i][j]
                for di, dj in nbrs:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < m and 0 <= nj < n:
                        ct += 1
                        s += img[ni][nj]
                newImg[i][j] = s//ct
        return newImg