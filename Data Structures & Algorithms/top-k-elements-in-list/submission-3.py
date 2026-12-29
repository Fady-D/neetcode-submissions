class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        hashMap = defaultdict(int)
        for num in nums:
            hashMap[num] += 1
        # uses a lambda function to sort by frequencies instead of using
        # expensive checks later on.
        values = sorted(hashMap.items(),key=lambda x:x[1], reverse=True)
        
        for i in range(k):
            result.append((values[i])[0])

        return result