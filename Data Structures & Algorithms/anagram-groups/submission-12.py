class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = {}

        for i in range(len(strs)):
            word = "".join(sorted(strs[i]))
            if word in anagrams:
                anagrams[word].append(strs[i])
            
            else:
                anagrams[word] = [(strs[i])]
            
        return list(anagrams.values())