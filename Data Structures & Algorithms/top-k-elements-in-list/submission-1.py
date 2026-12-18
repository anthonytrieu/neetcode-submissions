class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hash map to store int:freq
        freqCounter = {}
        # stores frequency by indicie 
        freq = [[] for i in range(len(nums) + 1)]

        # gets current count and returns 0 if not there or +1
        for num in nums:
            freqCounter[num] = freqCounter.get(num, 0) + 1
        
        for num, count in freqCounter.items():
            # num will appear count number of times (storing by count)
            freq[count].append(num)
        # want top K elements
        res = [] 
        # len of freqCounter, go to 0, and decrement
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


        








        # iterate through array and increment counter
        # for val in nums:
        #     if val not in freqCounter:
        #         freqCounter.append(val)
        #         freqCounter[item] = 1
        #     freqCounter[item] +=1
        
        # how do we track the highest freq number

            
        