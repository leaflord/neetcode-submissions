class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        for _ in range(len(heap) - 1):
            fst, snd = heapq.heappop(heap), heapq.heappop(heap)
            heapq.heappush(heap, fst-snd)
        return - heapq.heappop(heap)