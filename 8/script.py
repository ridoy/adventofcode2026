with open('input.txt', 'r') as f:
#with open('test.txt', 'r') as f:
  lines = f.readlines()

seed = lines[0].split(": ")[1].rstrip()
start = int(lines[1].split(": ")[1]) + 100000000000000
length = int(lines[2].split(": ")[1])
print(seed)

def apply(s: str, n: int):
  start = n-1
  end = 2*n-1
  new_str = s + s[start:end][::-1]
  return new_str

i = 1
while len(seed) < start + length:
  seed = apply(seed, i)
  i += 1
  if (i % 10000000 == 0): print(f"iteration {i}")

print(length)
print(seed[start-1:(start-1+length)])
