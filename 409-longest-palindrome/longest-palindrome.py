class Solution(object):
    def longestPalindrome(self, s):

        total ={}
        for i in range(len(s)):
            if s[i] in total:
                total[s[i]]+=1
            else:
                total[s[i]] = 1
        ans = 0
        odd = False

        for key in total:
            if total[key] % 2 == 0:
                ans += total[key]
            else:
                ans += total[key]-1
                odd = True
        if odd:
            ans += 1
        
        return ans

          


       