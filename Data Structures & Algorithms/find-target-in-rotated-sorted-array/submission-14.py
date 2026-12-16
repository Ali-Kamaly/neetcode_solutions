class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l_pointer, r_pointer = 0, (len(nums)-1)
        mid = (len(nums)-1)//2

        while l_pointer<=r_pointer:
            if target == nums[mid]:
                return mid
            if nums[mid]>nums[r_pointer]:
                #the cliff lies on right side
                if target<=nums[r_pointer] or target>=nums[mid]:
                    #go to right branch, target lives there
                    l_pointer = mid + 1
                else:
                    #go to left branch, target lives there
                    r_pointer = mid-1
            elif target>=nums[mid] and target<=nums[r_pointer]:
                #go to right branch, target lives there
                l_pointer = mid + 1
            else:
                r_pointer = mid-1

            mid = (l_pointer+r_pointer)//2
        if target == nums[mid]:
            return mid
        return -1