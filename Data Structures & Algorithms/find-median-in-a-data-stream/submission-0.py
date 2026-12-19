import heapq

class MedianFinder:

    def __init__(self):
        # left side
        self.left = []
        # right side
        self.right = []

    def addNum(self, num: int) -> None:
        if len(self.left) == 0 and len(self.right) == 0:
            self.left.append(num)
            return

        # check which to append to 
        if num < self.left[0]:
            heapq.heappush_max(self.left, num)
        else:
            heapq.heappush(self.right, num)

        # rebalance
        if abs(len(self.right) - len(self.left)) > 1:
            if len(self.right) > len(self.left):
                tmp = heapq.heappop(self.right)
                heapq.heappush_max(self.left, tmp)
            else:
                tmp = heapq.heappop_max(self.left)
                heapq.heappush(self.right, tmp)


    def findMedian(self) -> float:
        if len(self.right) > len(self.left):
            return self.right[0]
        elif len(self.right) < len(self.left):
            return self.left[0]
        else:
            return (self.left[0] + self.right[0]) /2

        