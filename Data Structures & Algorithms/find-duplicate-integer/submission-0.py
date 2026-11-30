class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # find a cycle (slow and fast pointer)
        slow1 = 0
        fast = 0
        slow2 = 0

        while nums:
            slow1 = nums[slow1]
            fast = nums[nums[fast]]

            if slow1 == fast:
                break

        # use the slow pointer from above and its position
        # use another slow pointer
        # move both pointers until they meet

        while nums:
            slow2 = nums[slow2]
            slow1 = nums[slow1]

            if slow1 == slow2:
                return slow1

        # time complexity: o(n) we detect a cycle on the first loop in O(n). Then we 
        # find the cycle entrance for the second loop.
        # space complexity: o(1) we are not storing any part of the array












        # this is o(n) space bc we store the array in a hash set and o(n) time complexity
        # because we iterate through the whole list once
        # hash set
        # seen = set()
        # found = 0

        # for num in nums:
        #     if num in seen:
        #         found = num
        #     seen.add(num)
        # return found


        # use hash set to find the duplicate values

        # make a var called found and we return it
        # found is going to be equaled to the integer