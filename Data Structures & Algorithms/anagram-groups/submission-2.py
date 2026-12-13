class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for value in strs:
            key = tuple(sorted(value))
            if key not in result:
                result[key] = []
            result[key].append(value)
        return list(result.values())
            
            

        