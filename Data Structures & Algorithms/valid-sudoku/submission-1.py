class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # think 3 inidividual hashmaps for rows, col, and squares
        row_dict = defaultdict(set) # hashmap where value is a set
        col_dict = defaultdict(set)
        squares_dict = defaultdict(set)

        for i in range(len(board)) :
            for j in range(len(board[i])) :
                val = board[i][j]

                if val == "." :
                    continue

                elif val in row_dict[i] :
                    return False
                
                elif val in col_dict[j] :
                    return False

                elif val in squares_dict[(i // 3, j // 3)] :
                    return False
                
                else :
                    row_dict[i].add(val)
                    col_dict[j].add(val)
                    squares_dict[(i // 3, j // 3)].add(val)
        
        return True
                