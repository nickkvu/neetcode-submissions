class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_hash = {}
        my_result = []

        for num in nums :
            my_hash[num] = 1 + my_hash.get(num, 0)

        tuple_list = list(my_hash.items())
        tuple_list.sort(key=lambda item: item[1], reverse=True)

        for item in tuple_list[:k] :
            my_result.append(item[0])

        return my_result