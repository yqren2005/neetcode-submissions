class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            k = tuple(sorted(s))
            d[k] = d.get(k, []) + [s]
        # print(d)
        return list(d.values())
