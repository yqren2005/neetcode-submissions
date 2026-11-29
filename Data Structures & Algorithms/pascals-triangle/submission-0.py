class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ans = [[1]] #since numRows >= 1
        for _ in range(numRows - 1):
            old_row = [0] + ans[-1] + [0]
            new_row = []
            for i in range(len(ans[-1]) + 1):
                new_row.append(old_row[i] + old_row[i + 1])
            ans.append(new_row)
        return ans
