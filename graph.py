import heapq

class Graph:
    def __init__(self):
        self.edges = {}

    def add_edge(self, u, v, w):
        self.edges.setdefault(u, []).append((v, w))
        self.edges.setdefault(v, []).append((u, w))

    def dijkstra(self, start):
        dist = {}
        for node in self.edges:
            dist[node] = float("inf")
        dist[start] = 0
        pq = [(0, start)]
        while pq:
            current_dist, node = heapq.heappop(pq)
            if current_dist > dist[node]:
                continue
            for neigh, w in self.edges[node]:
                new_cost = current_dist + w
                if new_cost < dist[neigh]:
                    dist[neigh] = new_cost
                    heapq.heappush(pq, (new_cost, neigh))
        return dist
