class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        sequences = defaultdict(set)
        longest = 0

        for i, val in enumerate(nums) :
            if val - 1 not in num_set :
                count = 1
                for i in range(1, len(nums)) :
                    if val + i in num_set :
                        count += 1
                    else : 
                        break
                
                if count > longest : 
                    longest = count

        return longest
        

