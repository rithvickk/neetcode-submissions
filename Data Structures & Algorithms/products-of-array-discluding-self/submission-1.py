class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = nums.count(0)
        if zeros > 1:
            return [0] * len(nums)

        total = 1
        for i in nums:
            if i != 0:
                total = i * total

        answer = []
        for i in nums:
            if zeros:
                answer.append(total if i == 0 else 0)
            else:
                answer.append(total // i)
        
        return answer