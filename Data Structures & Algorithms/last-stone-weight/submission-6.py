class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            fst = heapq.heappop(heap)
            snd = heapq.heappop(heap)
            if snd > fst:
                heapq.heappush(heap, fst-snd)
        heap.append(0) # to avoid NPE
        return - heap[0]