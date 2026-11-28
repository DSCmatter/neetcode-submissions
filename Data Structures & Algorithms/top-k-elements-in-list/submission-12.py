class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            # count how many times the value occurs 
            count[n] = 1 + count.get(n, 0) # 0 is for default value of n if its doesnt exists

        for n, c in count.items(): # key value pair
            freq[c].append(n) 

        res = []

        for i in range(len(freq) - 1, 0, -1): # -1 -> last index, going till 0 and decrement by 1  
            for n in freq[i]: # if n is not empty 
                res.append(n) # append n value to res 
                if len(res) == k:
                    return res
        