# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy

        carry = 0
        while l1 or l2 or carry: # carry in while loop for edge case
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            # new digit
            val = v1 + v2 + carry
            # 15
            carry = val // 10 # gives us 1.5
            val = val % 10 # gives us 1

            curr.next = ListNode(val)
            
            # move pointers
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next

        # edge case: 8 + 7 = 15, l1 and l2 would only include the 5 without having added the 1
        # needs another iteration to store 1.
        # carry remains after both linked lists traversed.

        # attempt before looking at solution
        # dummy = ListNode(0)

        # curr = dummy
        # while l1 or l2:
        #     currSum = l1.val + l2.val # add node
        #     currNode = ListNode(currSum) # create node with value of currSum
        #     curr.next = currNode # the next node in curr represents currNode
        #     curr = curr.next # move the pointer
        #     l1 = l1.next
        #     l2 = l2.next
        # return dummy.next
            

            
