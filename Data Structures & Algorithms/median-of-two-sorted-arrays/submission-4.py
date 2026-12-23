class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #better solution
        
        i=j=0
        n=len(nums1)
        m=len(nums2)
        result=[]
        while i<n and j<m:
            if nums1[i]<nums2[j]:
                result.append(nums1[i])
                i+=1
            else:
                result.append(nums2[j])
                j+=1
        
        result.extend(nums1[i:])
        result.extend(nums2[j:])
        k=len(result)
        mid=k//2
        if k%2==1:
            return float(result[mid])
        else:
            return (result[mid-1]+result[mid])/2

        