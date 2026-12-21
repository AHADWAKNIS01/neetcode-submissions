class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #brute force comaparing every element
        n=len(nums)
        
        for i in range(n):
            if nums[i]==target:
                return i
        return -1

        