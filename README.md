# 32 Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over each map's dispatch hubs, reporting the reachable
node count and the sum of shortest distances. Edges are packed into single
integers (target in the high bits, length in the low 20 bits); the solver
picks a plain reachability walk for all-zero lengths, a dense O(N^2) scan for
small dense maps, Dial's circular buckets for small bounded lengths, and a
packed-entry binary heap otherwise. Reads /input/<id>.in, writes
/output/<id>.out.
