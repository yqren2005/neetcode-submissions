class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        rows, cols = len(board), len(board[0])
        ans = []

        # build a Trie
        trie = {}
        for word in words:
            curr = trie
            for char in word:
                if char not in curr:
                    curr[char] = {}
                curr = curr[char]
            curr["*"] = word

        def dfs(r, c, path):
            if "*" in path:
                ans.append(path["*"])
                path.pop("*")  # avoid searching dup, continue

            if not (0 <= r < rows) or not (0 <= c < cols):
                return

            char = board[r][c]
            if char == "#" or char not in path:
                return

            if path[char] == {}:  # not leading to a word
                path.pop(char)
                return

            board[r][c] = "#"
            dfs(r + 1, c, path[char])
            dfs(r - 1, c, path[char])
            dfs(r, c + 1, path[char])
            dfs(r, c - 1, path[char])
            board[r][c] = char

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)
        return ans


        