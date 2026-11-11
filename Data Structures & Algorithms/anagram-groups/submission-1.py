class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        my_hash = defaultdict(list)

        for word in strs :
            word_list = [0] * 26

            for c in word : 
                word_list[ord(c) - ord('a')] += 1
            
            my_hash[tuple(word_list)].append(word)

        return list(my_hash.values())