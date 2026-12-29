import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        result = []
        hashMap = defaultdict(int)

        for num in nums:
            hashMap[num] += 1

        # Maintain a min-heap of the k most frequent elements
        for num, freq in hashMap.items():
            heapq.heappush(heap, (freq, num))

            if len(heap) > k:
                heapq.heappop(heap)
        for i in range(k):
            result.append((heap[i])[1])

        return result