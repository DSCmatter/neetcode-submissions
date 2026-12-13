class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            freq = {}
            for c in s:
                if c in freq:
                    freq[c] += 1
                else: 
                    freq[c] = 1 
            key = tuple(sorted(freq.items()))
            if key not in groups:
                groups[key] = []
            groups[key].append(s)
        return list(groups.values())