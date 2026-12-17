# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
            dummy node keeps track of head
            iterate through list once to get total length of list
            of list
            2nd iteration does the replacement
        """
        dummyNode = ListNode(next=head)

        listLength = 0
        cur = head
        while cur:
            listLength += 1
            cur = cur.next

        removeIdx = listLength - n
        prev = dummyNode
        cur = head
        while removeIdx > 0:
            prev = cur
            cur = cur.next
            removeIdx-=1

        prev.next = cur.next
        cur.next = None


        return dummyNode.next