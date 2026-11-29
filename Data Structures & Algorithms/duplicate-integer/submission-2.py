class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # hash set
        seen = set()

        for num in nums:
            if num in seen:
                return True
            
            # append num to seen
            seen.add(num)

        return False




        