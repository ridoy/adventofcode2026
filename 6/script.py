from collections import defaultdict

#with open("test.txt", "r") as f:
with open("input.txt", "r") as f:
  manual = [x.rstrip() for x in f.readlines()]

# Construct graph...
graph = defaultdict(set)
for entry in manual:
  node, neighbors = entry.split("-")
  neighbors = neighbors.split(",")
  for neighbor in neighbors:
    graph[neighbor].add(node)
    graph[node].add(neighbor)

# make it a dict of lists to make it easier to deal with
graph = defaultdict(list, ((k, list(v)) for k,v in graph.items()))

# traverse until you find a degree 2 node
corner = None
for k,v in graph.items():
  if len(v) == 2:
    corner = k
    break

# traverse 3 degree neighbors, but make sure you're going in the same direction
# node IDs are unique so just use a set

dims = []
for i in range(2):
  curr = graph[corner][i] # corner will have two neighbors
  done = False
  seen = set([corner])
  length = 2
  while not done:
    # should only have one 3-degree neighbor that hasn't been seen, or a 2 degree neighbor
    neighbors = [n for n in graph[curr] if len(graph[n]) in (2,3) and n not in seen]
    assert len(neighbors) == 1
    seen.add(curr)
    neighbor = neighbors[0]
    length += 1
    if len(graph[neighbor]) == 2: done = True
    curr = neighbor
  dims.append(length)

h, w = dims[0]//2, dims[1]//2

# then go in a zig zag pattern, keeping track of previous row neighbors.
# next is always a neighbor to some node in a previous row and not in seen
# do this prod(dims)/2 or so times and curr == center node

curr = graph[corner][0] # either go right or down
seen = set([corner, curr])
count = 2
first_row = True
neighbors_of_seen = set(graph[corner] + graph[curr])
print(corner, 1)
print(curr, count)
while count < ((dims[0] * dims[1]) // 2) + 2:
  # go down the row...
  while count % dims[0] != 0:
    neighbors = graph[curr]
    if first_row:
      neighbor = [n for n in neighbors if len(graph[n]) in (2,3) and n not in seen][0]
    else:
      # 2 neighbors not in seen: pick the 1 that has a neighbor in seen
      neighbor = [n for n in neighbors if n in neighbors_of_seen and n not in seen][0]
    neighbors_of_seen.update(neighbors)
    seen.add(neighbor)
    curr = neighbor
    count += 1
    if count >= ((dims[0] * dims[1]) // 2) + 2:
      break
    print(curr, count)
  if count >= ((dims[0] * dims[1]) // 2) + 2:
    break
  first_row = False
  # turn around!
  curr = [n for n in graph[curr] if n not in seen][0]
  count += 1
  seen.add(curr)
  print(curr, count)



