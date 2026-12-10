from collections import defaultdict

class Graph:
  def __init__(self, filename: str):
    self.graph = self.file_to_graph(filename)
    self.corners = self.find_corners(self.graph)
    self.length = self.find_length(self.graph, self.corners)

  def file_to_graph(self, filename: str) -> defaultdict[int, list[int]]:
      with open(filename, "r") as f:
        manual = [x.rstrip() for x in f.readlines()]
      graph = defaultdict(set)
      for entry in manual:
        node, neighbors = entry.split("-")
        neighbors = neighbors.split(",")
        for neighbor in neighbors:
          graph[neighbor].add(node)
          graph[node].add(neighbor)
      # make it a dict of lists to make it easier to deal with
      graph = defaultdict(list, ((k, list(v)) for k,v in graph.items()))
      return graph

  def find_corners(self, graph: defaultdict[int, list[int]]) -> list[int]:
    return [node for node,neighbors in graph.items() if len(neighbors) == 2]

  def find_length(self, graph: defaultdict[int, list[int]], corners: list[int]) -> int:
    # start from corner, traverse 3-degree neighbors until you find the next corner
    corner = self.corners[0]
    curr = graph[corner][0] # pick 1 of 2 neighbors doesn't matter, graph is square
    seen = set([corner])
    length = 2
    while len(graph[curr]) > 2:
      seen.add(curr)
      length += 1
      neighbors = graph[curr]
      next_node = [n for n in neighbors if len(graph[n]) in (2,3) and n not in seen][0]
      curr = next_node
    return length

  def part1(self):
    # pick a corner, any corner, then insert row by column into an array for easy transpose
    corner = self.corners[0]
    start_of_row = corner
    curr = self.graph[corner][0]
    seen = set([corner])
    neighbors_of_seen = set() # used to ensure our path is hugging the prev row instead of picking random neighbors

    print(start_of_row, curr)
    for row in range(self.length):
      while len(self.graph[curr]) > 2:
        seen.add(curr)
        neighbors = self.graph[curr]
        neighbors_of_seen.update(neighbors)
        # len = 3 so we follow nodes on the top edge, and not in seen so we dont go backwards
        neighbor = [n for n in neighbors if len(neighbors) == 3 and n not in seen][0] # follow edge
        curr = neighbor
        print(curr)
      start_of_row = [n for n in self.graph[start_of_row] if n not in seen][0]
      print(start_of_row)
      seen.add(start_of_row)
    

    
if __name__ == "__main__":
  graph = Graph("test.txt")
  graph.part1()
