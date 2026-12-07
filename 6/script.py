# approach:
# create graph
# find a node with degree 2: this is a corner
# pick one of its 2 neighbors with degree 3: outside edge 
# repeat until you get to another node of degree 2
# return to original node and pick the other neighbor of degree 3
# now you have height and width of grid
# so go halfway to either edge, and traverse (other_dim)/2 nodes to the center node
# profit
