class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        map = {}

        for s in strs:

            char = [0] * 26
            
            for c in s:
                char[ord(c) - ord('a')] += 1

            key = str(char)

            map.setdefault(key, []).append(s)

        
        res = []
        for v in map.values():
            res.append(v)

        return res
            