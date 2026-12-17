import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NodeWrapper:
    def __init__(self, node):
        self.node = node

    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummyNode = ListNode()
        minHeap = []

        for lst in lists:
            if lst:
                heapq.heappush(minHeap, NodeWrapper(lst))

        cur = dummyNode
        while minHeap:
            cur.next = heapq.heappop(minHeap).node
            cur = cur.next
            if cur.next:
                heapq.heappush(minHeap, NodeWrapper(cur.next))


        return dummyNode.next