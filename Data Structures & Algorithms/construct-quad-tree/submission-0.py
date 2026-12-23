"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def build(row, col, size):
            for r in range(row, row + size):
                for c in range(col, col + size):
                    if grid[r][c] != grid[row][col]:
                        half = size // 2
                        topLeft     = build(row,        col,        half)
                        topRight    = build(row,        col + half, half)
                        bottomLeft  = build(row + half, col,        half)
                        bottomRight = build(row + half, col + half, half)
                        return Node(1, False, topLeft, topRight, bottomLeft, bottomRight)

            return Node(grid[row][col], True, None, None, None, None)

        return build(0, 0, len(grid))