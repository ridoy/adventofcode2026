class SquareCounter:
  def count_squares(self, grid: list[list[int]], include_rotated: bool=False) -> int:
    num_squares = 0
    # outer two loops check each cell for a #
    # this is the candidate "top left" corner (r,c) of a potential square
    for r, row in enumerate(grid):
      for c, col in enumerate(row):
        if grid[r][c] != "#": continue
        # inner loops find squares where (r,c) is the top left corner 
        for i in range(r, len(grid)):
          # if we're not counting rotations, don't look at rows below our top left corner for the top right corner
          if not include_rotated and i > r: break 
          for j in range(c+1, len(grid[0])):
            if grid[i][j] != "#": continue
            num_squares += 1 if self.check_corners(grid, (r,c), (i,j)) else 0
    return num_squares

  def check_corners(self, grid: list[list[int]], top_left: tuple[int,int], top_right: tuple[int,int]) -> bool:
    # corner 1 is r,c and corner 2 is r+a,c+b
    r_1, c_1 = top_left
    r_2, c_2 = top_right
    a = r_2 - r_1 # row distance of top left and top right corners
    b = c_2 - c_1 # col distance of top left and top right corners
    r_3, c_3 = r_2 + b, c_2 - a
    r_4, c_4 = r_1 + b, c_1 - a
    # bounds check
    if not (0 <= r_3 < len(grid)) or not (0 <= c_3 < len(grid[0])): return False
    if not (0 <= r_4 < len(grid)) or not (0 <= c_4 < len(grid[0])): return False
    # check bottom left and bottom right corners are cells with # in them
    if grid[r_3][c_3] != "#" or grid[r_4][c_4] != "#": return False
    return True

if __name__ == "__main__":
  with open('input.txt', 'r') as f:
    grid = [list(line[:-1]) for line in f.readlines()]
  sq_counter = SquareCounter()
  count = sq_counter.count_squares(grid)
  print(f"number of tree squares: {count}")
  rotated_count = sq_counter.count_squares(grid,include_rotated=True)
  print(f"number of tree squares counting rotations: {rotated_count}")

