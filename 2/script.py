import argparse
from collections import Counter

class DistanceFinder:
  def __init__(self):
    self.ch_to_index = {ch:i for i, ch in enumerate("roygbv")}
    self.length = len("roygbv")

  # f(program) -> (program', distance) s.t. compute_distance(program') is maximized
  def rearrange_path(self, program: str, curr: str="r", new_prg: str="", distance: int=0) -> tuple[str, int]:
    # start with r, once those are exhausted pick next char that is furthest from r and unvisited
    counts = Counter(program)
    order = "rvbgyo"
    while order:
      next_ch, order = order[0], order[1:]
      if counts[next_ch] == 0: continue
      new_prg += next_ch * counts[next_ch]
      distance += self.compute_distance(next_ch, curr=curr)
      distance += (counts[next_ch] - 1) * self.length
      curr = next_ch
    return (new_prg, distance)

  # f(program) -> distance
  def compute_distance(self, program: str, distance: int=0, curr: str="r") -> int:
    for ch in program:
      if self.ch_to_index[ch] > self.ch_to_index[curr]:
        distance += self.ch_to_index[ch] - self.ch_to_index[curr]
      else:
        # gotta wrap around e.g if you're on o going to r then oygbvr. 5 shifts
        distance += (self.length - self.ch_to_index[curr]) + self.ch_to_index[ch]
      curr = ch
    return distance
  

def run_tests():
  distance_finder = DistanceFinder()
  assert(distance_finder.compute_distance("roygbv") == 11)
  assert(distance_finder.compute_distance("vbgyor") == 30)
  assert(distance_finder.compute_distance("vvvvvv") == 35)
  assert(distance_finder.rearrange_path("vrvbvg") == ('rvvvbg', 33))
  assert(distance_finder.rearrange_path("groovyyoyo") == ('rvgyyyoooo', 55))
  assert(distance_finder.rearrange_path("roygbvroygbvroygbv") == ('rrrvvvbbbgggyyyooo', 103))
  print("all tests passed.")


if __name__ == "__main__":
  parser = argparse.ArgumentParser()
  parser.add_argument("--run-tests", action="store_true", help="Run tests")
  args = parser.parse_args()
  if args.run_tests:
    run_tests()

  with open("input.txt", "r") as f:
    program = f.read().rstrip()
  distance_finder = DistanceFinder()
  distance = distance_finder.compute_distance(program)
  rearranged_program, new_distance = distance_finder.rearrange_path(program)

  print(f"distance of program is: {distance}")
  print(f"new distance of program after rearranging is: {new_distance}")

