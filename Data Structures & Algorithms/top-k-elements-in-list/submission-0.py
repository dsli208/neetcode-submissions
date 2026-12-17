class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hMap = {}

        for n in nums:
            if n not in hMap:
                hMap[n] = 1
            else:
                hMap[n] += 1

        sorted_items = sorted(hMap.items(), key=lambda item: item[1], reverse=True)
        return [item[0] for item in sorted_items[:k]]
