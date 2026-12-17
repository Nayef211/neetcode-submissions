class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freqCount = Counter(nums)
        # return [k[0] for k in freqCount.most_common(k)]

        count = {}
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        

        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])

        return res
        