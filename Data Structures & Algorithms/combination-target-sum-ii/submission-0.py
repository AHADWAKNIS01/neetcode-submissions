class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        n=len(candidates)
        #optimal apporach 
        result=[]
        candidates.sort()
        
        def solver(index,subset,result,total):
            if total==target:
                result.append(subset.copy())
                return result
            if total>target or index>=n:
                return

            subset.append(candidates[index])
            new_total=total+candidates[index]

            solver(index+1,subset,result,new_total)
            subset.pop()

            new_total=total
            next_index=index+1

            while next_index<n and candidates[index]==candidates[next_index]:
                next_index+=1

            
            solver(next_index,subset,result,new_total)

        solver(0,[],result,0)
        return result


        