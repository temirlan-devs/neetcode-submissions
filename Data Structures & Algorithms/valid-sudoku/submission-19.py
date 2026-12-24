class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        ROWS = len(board)
        COLS = len(board[0])

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)


        for r in range(ROWS):
            for c in range(COLS):
                cur = board[r][c]
                if cur == '.':
                    continue

                squareKey = ((r // 3), (c // 3))
                invalidRow = cur in rows[r]
                invalidCol = cur in cols[c]
                invalidSquare = cur in squares[squareKey]
                invalid = invalidRow or invalidCol or invalidSquare

                if invalid:
                    return False

                rows[r].add(cur)
                cols[c].add(cur)
                squares[squareKey].add(cur)

        return True