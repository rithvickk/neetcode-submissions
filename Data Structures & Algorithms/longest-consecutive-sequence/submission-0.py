class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sort = sorted(nums)
        answer = []
        i = 0
        count = 1

        while i < len(sort) - 1:
            if sort[i] == sort[i+1]:
                pass
            elif sort[i] + 1 == sort[i+1]:
                count += 1
            else:
                answer.append(count)
                count = 1

            i += 1

        answer.append(count)
        return max(answer)