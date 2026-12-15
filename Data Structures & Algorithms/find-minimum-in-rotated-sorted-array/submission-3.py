class Solution:
    def findMin(self, nums: List[int]) -> int:
        mid = (len(nums)-1)//2
        l, r = 0, len(nums)-1
        middle=0

        if nums[mid]>nums[r]:
            #min lies on right branch
            #ignore left tree, including mid val
            l = mid+1
            
        else:
            #min lies on left branch
            #ignore right tree, NOT including mid val
            r = mid

        while l<r:
                middle = (l+r)//2
                if nums[middle] > nums[r]:
                    #min lies on next right branch...
                    l = middle+1
                else:
                    r = middle
        return nums[l]