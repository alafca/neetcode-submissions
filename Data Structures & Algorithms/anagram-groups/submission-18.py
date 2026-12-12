class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = {}

        for i in range(len(strs)):
            sorted_word = "".join(sorted(strs[i]))
            if sorted_word in anagrams:
                anagrams[sorted_word].append(strs[i])
            
            else:
                anagrams[sorted_word] = [(strs[i])]
            
        return list(anagrams.values())