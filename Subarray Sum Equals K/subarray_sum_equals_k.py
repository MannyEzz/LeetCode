class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        count = 0
        current_sum = 0

        for num in range(len(nums)):
            current_sum+=nums[num]

            if current_sum - k in seen:
                count+=seen[current_sum-k]
            
            seen[current_sum]= seen.get(current_sum,0)+1
        return count