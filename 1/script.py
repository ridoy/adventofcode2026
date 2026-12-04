from collections import Counter
import math

with open('input.txt', 'r') as f:
  nums = [int(x) for x in f.readlines()]
  counts = Counter(nums)
  most_common = counts.most_common()
  print(math.prod([x[0] for x in most_common[:3]]))
  print(math.prod([x[0] for x in most_common[:-4:-1]]))

