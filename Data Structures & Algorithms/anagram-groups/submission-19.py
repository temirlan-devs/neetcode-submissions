from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        anagrams = defaultdict(list)

        # O(n)
        for s in strs:

            key = [0] * 26
            for c in s:
                index = ord(c) - ord('a')
                key[index] += 1

            
            anagrams[str(key)].append(s)

        
        return list(anagrams.values())