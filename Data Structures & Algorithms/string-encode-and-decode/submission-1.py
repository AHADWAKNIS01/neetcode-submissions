class Solution:

    def encode(self, strs: List[str]) -> str:
        #optimal
        result=""
        for s in strs:
            #for every string added there lengh and then # then string sentences
            result+=str(len(s)) + "#" + s
        return result


    def decode(self, s: str) -> List[str]:
        i=0
        result=[]
        #traver till length and then j traverse till # then get the length and tehn extract the word and then append it 
        while i <len(s):
            j=i
            while s[j]!="#":
                j=j+1
            length=int(s[i:j])

            word=s[j+1:j+1+length]

            result.append(word)
            i=j+1+length
            j=j+1
        return result