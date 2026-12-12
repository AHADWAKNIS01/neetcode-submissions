class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Better approach: Hashing
        # Time: O(n²)
        # Auxiliary space: O(n)
        # Including stored triplets: O(n²)

        n = len(nums)
        result = set()

        for i in range(n):
            seen = set()

            for j in range(i+1, n):
                third = -(nums[i] + nums[j])

                if third in seen:
                    triplet = tuple(sorted([nums[i], nums[j], third]))
                    result.add(triplet)

                seen.add(nums[j])

        return [list(t) for t in result]