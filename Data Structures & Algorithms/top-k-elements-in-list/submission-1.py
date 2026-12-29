class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        hashMap = defaultdict(int)
        for num in nums:
            hashMap[num] += 1
        values = sorted(hashMap.values(), reverse=True)
        for i in range(k):
            for key in hashMap:
                if hashMap[key] == values[i]:
                    if key not in result:
                        result.append(key)
        return result