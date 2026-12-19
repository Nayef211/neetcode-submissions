"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        nodeMapping = {}

        def dfsHelper(curNode):
            if curNode in nodeMapping:
                return nodeMapping[curNode]

            newNode = Node(curNode.val)
            nodeMapping[curNode] = newNode

            for neighbor in curNode.neighbors:
                newNeighbor = dfsHelper(neighbor)
                newNode.neighbors.append(newNeighbor)
            
            return newNode


        dfsHelper(node)
        return nodeMapping[node]