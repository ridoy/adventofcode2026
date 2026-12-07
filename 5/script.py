import itertools

def count(ops: list[str]):
  # split instructions and remove brackets
  ops = [op[1:-1] for op in ops.split(" ")]
  groups = itertools.chain(
    ((x,) for x in ops), # singular ops
    itertools.product(ops,repeat=2), # groups of 2
    itertools.product(ops,repeat=3) # groups of 3 ops
  )
  display = Display()
  obtainable_nums = {}
  for group in groups:
    display.zero()
    for op in group: display.apply_op(op)
    obtainable_nums[display.value] = group
  return obtainable_nums

class Display:
  def __init__(self):
    self.value = 0

  # op: ops without brackets
  def apply_op(self, op: str) -> None:
    # TODO would regex make this look less dumb
    if op == "bksp":
      self.value //= 10
    elif op == "oct":
      # oct always starts with 0o with non-negative input, so 2:
      self.value = int(oct(self.value)[2:])
    elif "->" in op:
      a,b = op.split("->")
      self.value = int(str(self.value).replace(a,b))
    elif "/" in op:
      self.value //= int(op[1])
    elif "*" in op:
      self.value *= int(op[1])
    elif self.value == 0:
      self.value = int(op)
    else:
      self.value = (self.value * 10) + int(op)

  def zero(self) -> None:
    self.value = 0

if __name__ == "__main__":
  with open("input.txt", "r") as f:
    ops = f.read()
  result = count(ops)
  print(sum(result.keys()))
