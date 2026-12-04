class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)    
        
        freq = [[] for i in range(len(nums) + 1)]
        for num, count in d.items():
            freq[count].append(num)
        
        # 3. Your backward collection loop remains the same
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res