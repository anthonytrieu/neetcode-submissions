class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hash map where keys are the characters and values are the count
        countS = {}
        countT = {}

        # check the counts for s and t
        for char in s:
            if char not in countS:
                countS[char] = 1
            else:
                countS[char] += 1

        for char in t:
            if char not in countT:
                countT[char] = 1
            else:
                countT[char] += 1

        return countS == countT

        