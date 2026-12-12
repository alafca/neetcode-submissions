class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = [''.join(sorted(s)) for s in strs]
        sorted_strs_indexes = {}

        for i, s in enumerate(sorted_strs):
            if s not in sorted_strs_indexes:
                sorted_strs_indexes[s] = [i]
            elif s in sorted_strs_indexes:
                sorted_strs_indexes[s].append(i)
        
        anagram_list = []

        for s in sorted_strs_indexes:
            anagram_list.append([strs[index] for index in sorted_strs_indexes[s]])
        
        return anagram_list