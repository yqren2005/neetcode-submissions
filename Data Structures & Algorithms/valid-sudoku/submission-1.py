class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                char = board[r][c]
                if char == '.':
                    continue
                key = r // 3 * 3 + c // 3
                if (char in rows[r] or 
                    char in cols[c] or 
                    char in boxes[key]):
                    return False
                rows[r].add(char)
                cols[c].add(char)
                boxes[key].add(char)
        
        return True
        # O(9 ^ 2) | O(9 ^ 2)


