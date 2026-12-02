class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       #sorting based approach:sort and check
        # if len(s)!=len(t):
        #     return False

        # if  sorted(s)==sorted(t):
        #     return True

        # return False
#dictionary based
        # if len(s)!=len(t):
        #     return False
        
        # dic={}
        # for ch in s:
        #     dic[ch]=dic.get(ch,0)+1

        # for ch in t:
        #     dic[ch]=dic.get(ch,0)-1

        # for value in dic.values():

        #     if value!=0:
        #         return False
        # return True 


#count based
        if len(s)!=len(t):
             return False

        for ch in set(s):
            if s.count(ch)!=t.count(ch):
                return False
        return True


        

    


        

        

      