class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res=""
        first=strs[0]
        for char in range(len(strs)):
            word=strs[char]
            i=j=0

            while i < len(first) and j < len(word) and first[i] == word[j]:
                res+=first[i]
                i+=1
                j+=1
            first=res
            res=""
        return first