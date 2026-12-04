class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        
        for i, a in enumerate(nums):
            # Skip duplicates for the first number
            if i > 0 and a == nums[i - 1]:
                continue
                
            # Two pointers for the remaining array
            l, r = i + 1, len(nums) - 1
            while l < r:
                current_sum = a + nums[l] + nums[r]
                
                if current_sum > 0:
                    r -= 1
                elif current_sum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    # Skip duplicates for the second number
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                        
        return res