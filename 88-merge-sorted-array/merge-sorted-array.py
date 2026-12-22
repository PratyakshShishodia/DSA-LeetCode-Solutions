class Solution(object):
    def merge(self, nums1, m, nums2, n):
        # right = m+n-1
        # while n>0:
        #     if m > 0 and nums1[m-1]> nums2[n-1]:
        #         nums1[right] = nums1[m-1]
        #         m-=1
        #     else:
        #         nums1[right] = nums2[n-1]
        #         n-=1
        #     right -=1
        # return nums1

        i = 0
        j = 0
        result=[]
        while i < m and j < n:
            if nums1[i] < nums2[j]:
                result.append(nums1[i])
                i+=1
            else:
                result.append(nums2[j])
                j+=1
        while i < m :
            result.append(nums1[i])
            i+=1

        while j<n:
            result.append(nums2[j])
            j+=1

        nums1[:]= result

        return nums1

        