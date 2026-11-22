class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answers = []

        for index, val in enumerate(nums):
            if index>0 and val == nums[index-1]:
                #not using same values
                continue
            l, r = index+1, len(nums)-1
            while l<r:
                threeSum = val + nums[l] + nums[r]
                if threeSum<0:
                    l+=1
                elif threeSum>0:
                    r-=1
                else:
                    answers.append([val, nums[l], nums[r]])
                    l+=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1

        return answers