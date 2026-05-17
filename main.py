from graph import Graph
from allocator import assign_orders
from visualise import draw_graph

g = Graph()
g.add_edge("A", "B", 6)
g.add_edge("A", "F", 6)
g.add_edge("B", "C", 1)
g.add_edge("B", "F", 2)
g.add_edge("C", "D", 1)
g.add_edge("D", "E", 6)
g.add_edge("E", "F", 3)

riders = {"R1": "A","R2": "E","R3": "D"}
orders = {"O1": "A","O2": "C","O3": "F"}
assign_orders(g, riders, orders)
draw_graph()
