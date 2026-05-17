
import networkx as nx
import matplotlib.pyplot as plt

def draw_graph():
    G = nx.Graph()
    edges = [("A", "B", 6),("A", "F", 6),("B", "C", 1),("B", "F", 2),("C", "D", 1),("D", "E", 6),("E", "F", 3)]
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
    pos = {"A": (-1, 1),"B": (0, 1),"C": (1, 1),"D": (2, 1),"E": (2, 0),"F": (0, 0)}
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True,node_color="lightblue", node_size=2000,font_size=12, font_weight="bold")
    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=11)
    plt.title("Road Network Graph")
    plt.show()
