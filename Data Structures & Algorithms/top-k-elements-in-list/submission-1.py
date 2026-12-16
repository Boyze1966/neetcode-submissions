class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency={}
        for a in nums:
            frequency[a] = frequency.get(a, 0)+1
        return sorted(frequency, key=frequency.get, reverse=True)[0:k]

        