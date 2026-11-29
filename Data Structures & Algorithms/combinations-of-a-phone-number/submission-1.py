class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {'2':'abc',
                   '3':'def',
                   '4':'ghi',
                   '5':'jkl',
                   '6':'mno',
                   '7':'pqrs',
                   '8':'tuv',
                   '9':'wxyz'}
        ans = []
        path = []

        def bt(i):
            if i == len(digits):
                ans.append(''.join(path)) #builds a string of length n, so O(n)
                return
            for c in letters[digits[i]]:
                path.append(c)
                bt(i + 1)
                path.pop()
        
        if digits:
            bt(0)
        return ans
    # O(n 4^n)|O(n) (path len is n)
    # Under the problem's constraint n ≤ 4, the whole run is at most 4⁴ = 256 leaves, so it's effectively constant time.

