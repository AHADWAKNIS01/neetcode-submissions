class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #better approach :first find freq using the freq.get then reverse then return with k repeated
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1

        sort_num=sorted(freq,key=freq.get ,reverse=True)

        return sort_num[:k]
            
        

        