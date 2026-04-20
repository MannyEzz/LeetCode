class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Buff = {}
        """
        for i, num in enumerate(nums):
            Buff[num] = i

        for i, num in enumerate(nums):
            complement = target - num
            if complement in Buff and Buff[complement] != i:
                return([i, Buff[complement]])
        
        """
        """
        for i, num in enumerate(nums):
            complement = target - num
            if complement in Buff:
                return (Buff[complement], i)
            Buff[num] = i
        """
        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return ([i,j])
        """
        for i,num in enumerate(nums):
            
            if target - num in Buff:
                return(Buff[target-num],i)

            Buff[num] = i