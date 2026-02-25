class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        s = len(nums)
        count = Counter(nums)
        for key, items in count.items():
            if items > s//2:
                return key    
