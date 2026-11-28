from collections import defaultdict

def get_key(s):
    key = [0] * 26
    for c in s:
        key[ord(c) - ord("a")] += 1
    return tuple(key)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups[get_key(s)].append(s)
        return list(groups.values())