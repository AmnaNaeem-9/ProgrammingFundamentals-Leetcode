class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        smallerNumbers = []
        for i in range(len(nums)):
            count = 0
            for j in range (len(nums)):
                if nums[i] > nums[j] and j != i:
                   count += 1  
            smallerNumbers.append(count)       
        return smallerNumbers