# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #fast, slow
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        second = slow.next
        slow.next = None

        # reverse 2nd list in place
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        # merge the 2 lists
        first, second = head, prev
        while second:
            firstNext = first.next
            secondNext = second.next
            first.next = second
            second.next = firstNext
            first = firstNext
            second = secondNext
        


            
