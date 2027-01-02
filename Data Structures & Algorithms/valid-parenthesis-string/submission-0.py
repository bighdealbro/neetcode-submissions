class Solution:
    def checkValidString(self, s: str) -> bool:
        smin,smax=0,0
        for c in s:
            if(c=='('):
                smin,smax=smin+1,smax+1
            elif(c==')'):
                smin,smax=smin-1,smax-1
            else:
                smin,smax=smin-1,smax+1
            if(smax<0):
                return False
            if(smin<0):
                smin=0
        return smin==0
        