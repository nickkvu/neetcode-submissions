# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find Middle Using Slow + Fast Pointer
        slow = head
        fast = head

        # try while fast and fast.next
        while fast and fast.next :
            slow = slow.next
            fast = fast.next.next

        # think how to "split" the list into two
        second = slow.next
        slow.next = None

        # Reverse Right Half
        prev = None
        while second :
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        # Merge Like Merge Two Sorted List
        dummy = ListNode()
        curr = dummy
        while prev and head :
            curr.next = head
            curr = curr.next
            head = head.next

            curr.next = prev
            curr = curr.next
            prev = prev.next
        
        if head :
            curr.next = head
        elif prev :
            curr.next = prev

        