class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #brute force solution
        
        result=nums1+nums2
        n=len(result)
        mid=n//2
        result.sort()
        
        
        if n%2==0:
            return (result[mid-1]+result[mid])/2
        else:
            return result[mid]
            

        