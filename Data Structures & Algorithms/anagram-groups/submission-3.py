class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data={}

        for char in strs:
            count=[0]*26

            for i in char:
                count[ord(i)-ord('a')]+=1
            key= tuple(count)

            if key not in data:
                data[key]=[]
            data[key].append(char)
        return list(data.values())