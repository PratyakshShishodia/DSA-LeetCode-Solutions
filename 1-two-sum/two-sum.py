class Solution(object):
    def twoSum(self, nums, target):
        # for i in range (len(nums)):
        #     for j in range (i+1,(len(nums))):
        #         if nums[i] + nums[j] == target:
        #           return [i,j]


        f= {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in f:
               return [f[needed],i]
            f[nums[i]]= i
            

        
           
             
        


        