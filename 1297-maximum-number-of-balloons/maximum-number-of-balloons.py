class Solution(object):
    def maxNumberOfBalloons(self, text):
        
        need = {
            'b' :1,
            'a' :1,
            'l' :2,
            'o':2,
            'n':1
            
        }
        total ={}
        for i in range (len(text)):
            if text[i] in total:
                total[text[i]]+=1
            else:
                total[text[i]] =1
        ans = float("inf")
        for key in need:
            if key not in total:
                return 0

            ans = min(ans,total[key]//need[key])
        return ans