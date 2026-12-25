class Solution(object):
    def twoSum(self, numbers, target):
        # i = 0
        # n = len(numbers)
        # j = n-1
        # while i < j:
        #     if numbers[i] +numbers[j] == target:
        #         return [i+1,j+1]
        #     if numbers[i] + numbers[j] > target:
        #         j-=1
        #     if numbers[i] + numbers[j] < target:
        #         i+=1



        n = len(numbers)
        i =0 
        j = n-1
        while i < n:
            if numbers[i]+numbers[j]>target:
                j -=1
            elif numbers[i]+numbers[j]<target:
                i+=1

            else:
                return i+1, j+1
            







        