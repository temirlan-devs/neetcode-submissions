class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        rows = {}
        cols = {}
        squares = {}



        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == '.':
                    continue
                
                val = board[r][c]
                squareKey = str(r // 3) + "," + str(c // 3) 

                rowRule = val in rows.setdefault(r, set())
                colRule = val in cols.setdefault(c, set())
                sqaureRule = val in squares.setdefault(squareKey, set())

                if rowRule or colRule or sqaureRule:
                    return False

                rows[r].add(val)
                cols[c].add(val)
                squares[squareKey].add(val)

        return True

