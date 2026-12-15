class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l_pointer, r_pointer = 0, len(heights)-1
        max_water = 0
        while l_pointer<r_pointer:
            cur_width = r_pointer - l_pointer
            cur_area = min(heights[l_pointer], heights[r_pointer]) * cur_width
            max_water = max(cur_area, max_water)
            if heights[l_pointer] < heights[r_pointer]:
                l_pointer +=1
            else:
                r_pointer-=1

        return max_water