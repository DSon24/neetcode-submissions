class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = 1 + freq.get(i,0)
        
        top_k = []
        for n,c in freq.items():
            top_k.append([c,n])
        

        top_k.sort(reverse = True)

        ans = []
        for i in range(k):
            ans.append(top_k[i][1])
        return ans