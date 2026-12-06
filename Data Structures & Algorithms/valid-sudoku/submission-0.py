class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_in_row = [set() for _ in range(9)]
        seen_in_col = [set() for _ in range(9)]
        seen_in_box = [set() for _ in range(9)]
        
        for y,row in enumerate(board):
            for x,item in enumerate(row):
                which_box = x//3 + (y//3)*3
                if item != ".":
                    if item in seen_in_row[y]:
                        return False
                    else:
                        seen_in_row[y].add(item)
                        
                    if item in seen_in_col[x]:
                        return False
                    else:
                        seen_in_col[x].add(item)                        
                    
                    if item in seen_in_box[which_box]:
                        return False
                    else:
                        seen_in_box[which_box].add(item)                
        return True