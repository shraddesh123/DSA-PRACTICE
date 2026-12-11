class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)

        i = 0
        j = n - 1
        maximum = 0
        while i < j:
            minimum = (j - i) * min(heights[i], heights[j])
            

            maximum = max(maximum, minimum)

            if heights[i] <= heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
 

        return maximum
