class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        map = {'2':'abc',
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
                ans.append(''.join(path))
                return
            for c in map[digits[i]]:
                path.append(c)
                bt(i + 1)
                path.pop()
        
        if digits:
            bt(0)
        return ans

