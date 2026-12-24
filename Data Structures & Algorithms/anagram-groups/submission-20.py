from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        anagrams = defaultdict(list)

        # O(n) - time,where n is num of strings
        for s in strs:

            key = [0] * 26 # O(26) - space -> O(1)
            # O(m) - time, where m is the length of the string
            for c in s:
                index = ord(c) - ord('a')
                key[index] += 1

            # O(n) - space where n is the number of string cause it stores references. the nubmer of keys can also reach up to n
            anagrams[tuple(key)].append(s)

        
        return list(anagrams.values())

# Time complexity: O(n * m)
# Space complexity: 
# Total: O(n)
# Auxuilary: still O(n), cause even if we dont count the output which is the srtings themselve we still have n keys