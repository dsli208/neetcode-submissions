class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for list in matrix:
            if target in list:
                return True

        return False
        