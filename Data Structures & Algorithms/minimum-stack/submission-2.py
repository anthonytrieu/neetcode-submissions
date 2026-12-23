class MinStack:
    # the end of the array is the top of the stack
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        if not self.minStack: # empty
            self.minStack.append(val)

        elif val < self.minStack[-1]:
            self.minStack.append(val)

        else: # val > minStack[-1]
            self.minStack.append(self.minStack[-1])

        return self.stack.append(val)

    def pop(self) -> None: # need to consider when min is popped
        self.minStack.pop()
        return self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        

# what if we stored an array in descending order to get minVal and
# to keep track of it
# so we need to append to the minStack in a way where we always pop
# the min val