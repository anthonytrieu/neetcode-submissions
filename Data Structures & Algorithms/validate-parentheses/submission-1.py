class Solution:
    def isValid(self, s: str) -> bool:
        # pair the brackets w hashmap
        bracketToPair = {"}":"{",
                         ")":"(",
                         "]":"["}
        # initialize stack
        stack = []

        # loop through the string and look for opening brackets
        for char in s:
            if char not in bracketToPair:
                stack.append(char)
            # match closing brackets
            else:
                if not stack or stack[-1] != bracketToPair[char]:
                    return False
                stack.pop()

        return not stack # returns true if empty
                
                


# not stack checks for empty stack, stack[-1] is most recently added opening bracket. pairs[char] gets the expected opening bracket
# returns false if it doesnt match
            



            
        