class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        a = len(nums)
        left = 0
        right = 0
        while left<a:
            if nums[left]!=0:
                nums[left],nums[right]=nums[right],nums[left]
                right+=1
            left+=1
        print(nums)

        
        