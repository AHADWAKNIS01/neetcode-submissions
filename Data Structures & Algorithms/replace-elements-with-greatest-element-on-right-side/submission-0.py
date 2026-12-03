class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #brute force using maximum function
        n=len(arr)
        for i in range (n):
            maxi=-1
            for j in range(i+1,n):
                maxi=max(maxi,arr[j])

            arr[i]=maxi
        return arr
