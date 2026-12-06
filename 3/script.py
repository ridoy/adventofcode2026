class SquareCounter:
  def count_squares(self, grid: list[list[int]]) -> int:
    num_squares = 0
    for r, row in enumerate(grid):
      for c, col in enumerate(row):
        if grid[r][c] != "#": continue
        for i in range(c+1, len(row)):
          if grid[r][i] != "#": continue
          num_squares += 1 if self.check_corners(grid, (r,c), (r,i)) else 0
    return num_squares


  def check_corners(self, grid: list[list[int]], top_left: tuple[int,int], top_right: tuple[int,int]) -> bool:
    r_1, c_1 = top_left
    r_2, c_2 = top_right
    assert r_1 == r_2
    bottom_row = r_1 + c_2 - c_1

    if bottom_row >= len(grid): return False
    if grid[bottom_row][c_1] != "#": return False # check bottom left
    if grid[bottom_row][c_2] != "#": return False # check bottom right
    return True

  def count_squares_rotated(self, grid: list[list[int]]) -> int:
    num_squares = 0
    for r, row in enumerate(grid):
      for c, col in enumerate(row):
        if grid[r][c] != "#": continue
        for i in range(r+1, len(col)):
          for j in range(c+1, len(row)):
            if grid[i][j] != "#": continue
            num_squares += 1 if self.check_corners(grid, (r,c), (i,j)) else 0
    return num_squares

  def check_corners_rotated(self, grid: list[list[int]], top_left: tuple[int,int], top_right: tuple[int,int]) -> bool:
    pass

if __name__ == "__main__":
  with open('input.txt', 'r') as f:
    grid = [list(line[:-1]) for line in f.readlines()]
  sq_counter = SquareCounter()
  result = sq_counter.count_squares(grid)
  print(f"number of tree squares: {result}")

