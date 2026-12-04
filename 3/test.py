from script import SquareCounter

counter = SquareCounter()

grids = []
for i in range(10):
  f = open(f"test_cases/test{i}.txt", "r")
  grids.append([list(line[:-1]) for line in f.readlines()])
  f.close()

expected = {}
expected |= {i: 1 for i in range(4)}
expected |= {i: 2 for i in range(4,8)}
expected |= {8: 5}
expected |= {9: 30}

for test_id, expected_count in expected.items():
  print(f"test {test_id}...", end="")
  curr_grid = grids[test_id]
  actual_count = counter.count_squares(curr_grid)
  assert actual_count == expected_count, f"test {test_id} {expected_count=} {actual_count=}"
  print(f"pass")
