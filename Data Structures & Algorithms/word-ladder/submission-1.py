class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        # Use BFS to find steps
        adj_list = {}
        wordList.append(beginWord)
        n = len(beginWord)
        for w in wordList:
            for i in range(n):
                k = w[:i] + '*' + w[i + 1:]
                adj_list[k] = adj_list.get(k, []) + [w]
            
        # print(adj_list)

        q = [beginWord]
        visited = {beginWord}
        steps = 0
        while q:
            for _ in range(len(q)):
                w = q.pop(0)
                if w == endWord:
                    return steps + 1
                for i in range(n):
                    k = w[:i] + '*' + w[i + 1:]
                    for nei in adj_list[k]:
                        if nei in visited:
                            continue
                        visited.add(nei)
                        q.append(nei)
            steps += 1

        return 0

    # O((m ^ 2) * n), m=len(w), n=len(words)

    
