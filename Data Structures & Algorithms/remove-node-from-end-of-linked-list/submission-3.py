# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Two Pass Approach - Brute Force
        length = 0

        count = head
        while count :
            length += 1
            count = count.next
        
        dummy = head
        prev = dummy

        for i in range(length - n) :
            prev = dummy
            dummy = dummy.next

        if prev == dummy :
            return prev.next
        else :
            prev.next = dummy.next
            return head

