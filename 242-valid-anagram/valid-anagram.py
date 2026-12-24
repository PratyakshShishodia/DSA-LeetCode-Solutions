class Solution(object):
  def isAnagram(self, s, t):
    if len(s) != len(t):
            return False

    f = {}
    for i in range(len(s)):
        if s[i] in f:
            f[s[i]]+=1
        else:
             f[s[i]]= 1
    
    h = {}
    for j in range(len(t)):
        if t[j] in h:
            h[t[j]]+=1
        else:
            h[t[j]]=1

    for key in f:
        if key not in h:
            return False
        if f[key] != h[key]:
            return False
    return True
        