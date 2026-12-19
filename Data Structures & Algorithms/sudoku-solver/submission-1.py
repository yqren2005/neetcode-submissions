class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = set()
        digits = set('123456789')

        def get_idx(r, c):
            return r // 3 * 3 + c // 3

        def candidates(r, c):
            return digits - rows[r] - cols[c] - boxes[get_idx(r, c)]

        for r in range(9):
            for c in range(9):
                ch = board[r][c]
                if ch == '.':
                    empty.add((r, c))
                else:
                    rows[r].add(ch)
                    cols[c].add(ch)
                    boxes[get_idx(r, c)].add(ch)

        def dfs() -> bool:
            if not empty:
                return True
            
            best_cell, best_cands = None, None
            for r, c in empty:
                cands = candidates(r, c)
                if best_cands is None or len(cands) < len(best_cands):
                    best_cell, best_cands = (r, c), cands
                    if len(best_cands) == 0:
                        return False #unsolvable
                    if len(best_cands) == 1:
                        break #found perfect pick

            r, c = best_cell
            k = get_idx(r, c)
            empty.remove(best_cell)

            for ch in best_cands:

                board[r][c] = ch
                rows[r].add(ch)
                cols[c].add(ch)
                boxes[k].add(ch)

                if dfs():
                    return True

                rows[r].remove(ch)
                cols[c].remove(ch)
                boxes[k].remove(ch)
            
            board[r][c] = '.'
            empty.add(best_cell) #otherwise cell reset but stays out of empty
            return False

        dfs()

        # O(9 ^ m) | O(m), m = size of empty

