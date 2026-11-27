class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for ch in strs:
            count = [0] * 26
            for s in ch:
                count[ord(s) - ord('a')] += 1
            
            key = tuple(count)
            if key not in groups:
                groups[key]= []
            groups[key].append(ch)
        return list(groups.values())
