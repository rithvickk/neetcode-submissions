class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            currentsum = numbers[left] + numbers[right]
            
            if currentsum == target:
                return [1+left, 1+right]
            elif currentsum > target:
                right-=1
            else:
                left += 1
