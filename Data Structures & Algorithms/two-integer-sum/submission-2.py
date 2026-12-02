class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp={}
        for index,num in enumerate(nums):
            remains=target-num
            if remains in temp:
                return [temp[remains],index]
            temp[num]=index