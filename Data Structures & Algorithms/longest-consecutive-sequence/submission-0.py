class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #longest common sequence
        #brute force approach
        n=len(nums)
        
        nums.sort()
        if n==0:
            return 0

        count=1
        max_count=1
        for i in range(n-1):
            
            if nums[i+1]==nums[i]:
                continue

            elif nums[i+1]==nums[i]+1:
                count+=1

            else:
                count=1

            max_count=max(count,max_count)

        return max_count


            

                
        