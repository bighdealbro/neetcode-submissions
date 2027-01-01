class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count=Counter(nums)
        for k,i in count.items():
            if i>1:
                return True
        return False
        