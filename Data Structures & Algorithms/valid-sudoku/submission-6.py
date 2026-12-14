class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        columns = [set() for _ in range(9)]
        sub_boxes = [[set() for _ in range(3)] for _ in range(3)]
        for rn, row in enumerate(board):
            row_vals = set()
            for cn, val in enumerate(row):
                if val == '.':
                    continue
                if val in row_vals:
                    return False
                row_vals.add(val)
                if val in columns[cn]:
                    return False
                columns[cn].add(val)
                if val in sub_boxes[rn // 3][cn // 3]:
                    return False
                sub_boxes[rn // 3][cn // 3].add(val)
        return True