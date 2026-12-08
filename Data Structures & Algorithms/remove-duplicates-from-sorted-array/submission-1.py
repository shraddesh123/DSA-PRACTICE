class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = j = 0
        l = len(nums)

        while j < l:
            nums[i] = nums[j]
            while j < l and nums[i] == nums[j]:
                j += 1
            i += 1
        return i
