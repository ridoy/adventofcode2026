from script import SquareCounter

counter = SquareCounter()

def test_part1():
  grids = []
  for i in range(10):
    f = open(f"test_cases/part1/test{i}.txt", "r")
    grids.append([list(line[:-1]) for line in f.readlines()])
    f.close()

  expected = {}
  expected |= {i: 1 for i in range(4)}
  expected |= {i: 2 for i in range(4,8)}
  expected |= {8: 5}
  expected |= {9: 30}

  print("====== PART 1 ======")
  for test_id, expected_count in expected.items():
    print(f"test {test_id}...", end="")
    curr_grid = grids[test_id]
    actual_count = counter.count_squares(curr_grid)
    assert actual_count == expected_count, f"test {test_id} {expected_count=} {actual_count=}"
    print(f"pass")

def test_part2():
  grids = []
  for i in range(8):
    f = open(f"test_cases/part2/test{i}.txt", "r")
    grids.append([list(line[:-1]) for line in f.readlines()])
    f.close()

  expected = {}
  expected |= {i: 1 for i in range(4)}
  expected |= {i: 6 for i in range(4,6)}
  expected |= {6: 5}
  expected |= {7: 196}

  print("====== PART 2 ======")
  for test_id, expected_count in expected.items():
    print(f"test {test_id}...", end="")
    curr_grid = grids[test_id]
    actual_count = counter.count_squares(curr_grid, include_rotated=True)
    assert actual_count == expected_count, f"test {test_id} {expected_count=} {actual_count=}"
    print(f"pass")

if __name__ == "__main__":
  test_part1()
  test_part2()
