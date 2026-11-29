class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}

        for s in strs:
            char_count = [0] * 26
            for char in s:
                idx = ord(char) - ord('a')
                char_count[idx] += 1
            # key = tuple(char_count)
            # save mem, use sys.getsizeof() to check
            key = ','.join(str(count) for count in char_count)
            hash_map[key] = hash_map.get(key, []) + [s]

        return list(hash_map.values())

        