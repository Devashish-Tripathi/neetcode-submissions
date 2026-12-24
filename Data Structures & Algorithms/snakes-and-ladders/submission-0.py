from collections import deque
class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        def getPos(sq):
            r = (sq-1) // n
            c = (sq-1) % n
            if r % 2 == 1:
                c = n - 1 - c
            r = n - 1 - r
            return r, c
        
        q = deque([(1, 0)])
        visit = set()
        while q:
            sq, moves = q.popleft()
            for i in range(1, 7):
                nxtSq = sq + i
                r, c = getPos(nxtSq)
                if board[r][c] != -1:
                    nxtSq = board[r][c]
                if nxtSq == n*n:
                    return moves+1
                if nxtSq not in visit:
                    visit.add(nxtSq)
                    q.append((nxtSq, moves+1))
        
        return -1
