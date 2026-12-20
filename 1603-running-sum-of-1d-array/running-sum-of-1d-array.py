class Solution(object):
    def runningSum(self, nums):
       
    #    for i in range(1,len(nums)):
    #       nums[i]+=nums[i-1]
    #    return nums

     sum = 0
     for i in range(len(nums)):
        sum = nums[i]+sum
        nums[i] = sum
     return nums
    

        

