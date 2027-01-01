class Solution(object):
    def maxArea(self, height):
        # l = 0
        # n = len(height)
        # r = n-1
        # max_area = 0
        # while l < r:
        #     w = r-l
        #     h = min(height[l],height[r])
        #     area = w*h
            
        #     max_area = max(area,max_area)
        #     if height[l] < height[r]:
        #         l+=1
        #     else:
        #         r-=1
           
        # return max_area



        n = len(height)
        l =0
        r =n-1
        max_area=float('-inf')
        while l<r:

        
            area = min(height[l],height[r])*abs(r-l)
            max_area= max(max_area,area)

            if height[l]<height[r]:
              l+=1
            else:
               r-=1
         
        return max_area
            


        