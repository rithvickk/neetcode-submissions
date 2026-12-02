class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        longest = 0

        for i in numbers:
            if i - 1 not in numbers:
                count = 1

                while i + count in numbers:
                    count += 1

                longest = max(longest, count)

        return longest