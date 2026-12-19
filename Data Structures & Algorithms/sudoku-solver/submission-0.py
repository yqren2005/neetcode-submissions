class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        for r in range(9):
            for c in range(9):
                char = board[r][c]
                if char == '.':
                    empty.append((r, c))
                else:
                    rows[r].add(char)
                    cols[c].add(char)
                    boxes[r // 3 * 3 + c // 3].add(char)
        
        def dfs(i):
            if i == len(empty):
                return True
            
            r, c = empty[i]
            k = r // 3 * 3 + c // 3
            for char in '123456789':
                if char in rows[r] or char in cols[c] or char in boxes[k]:
                    continue
                board[r][c] = char
                rows[r].add(char)
                cols[c].add(char)
                boxes[k].add(char)
                if dfs(i + 1):
                    return True # propagate success, no undo
                rows[r].remove(char)
                cols[c].remove(char)
                boxes[k].remove(char)
            board[r][c] = '.'
            return False

        dfs(0)
        # O(9 ^ m) | O(m), m = empty cells

