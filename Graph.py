import random

class PickupNode:
    def __init__(self, weight : int, name : str, value : int):
        self.weight = weight
        self.name = name
        self.value = value

class Edge:
    def __init__(self, firstPickup : PickupNode, secondPickup : PickupNode, energy_cost : int):
        self.node1 = firstPickup
        self.node2 = secondPickup
        self.energy_cost = energy_cost

class Graph:

    ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def __init__(self, nodes : list[PickupNode] = None, edges : list[Edge] = None):
        self.nodes = nodes if nodes is not None else []
        self.edges = edges if edges is not None else []
        self.adj_matrix = self.build_adj_matrix()

        self.total_value = 0
        self.path : list[PickupNode] = None

    ## Build the adjacency matrix for the graph, since the problem is the most dense a graph can be
    def build_adj_matrix(self) -> list:
        matrix = []
        for i in range(len(self.nodes)):
            list = []
            for j in range(len(self.nodes)):
                list.append(0)
            matrix.append(list)

        for edge in self.edges:
            node1_index = self.nodes.index(edge.node1) 
            node2_index = self.nodes.index(edge.node2)
            matrix[node1_index][node2_index] = edge.energy_cost
            matrix[node2_index][node1_index] = edge.energy_cost

        return matrix

    def __str__(self):
        return f"Graph with {len(self.nodes)} nodes and {len(self.edges)} edges."


    def add_node(self, node : PickupNode):
        self.nodes.append(node)

    def add_edge(self, edge : Edge):
        self.edges.append(edge)

    def generateRandomGraph(self, num_of_nodes : int):
        self.nodes = []
        self.edges = []
        for i in range(num_of_nodes):
            new_node : PickupNode = PickupNode(random.randint(1, 6), self.ALPHABET[i], random.randint(1, 6))
            self.add_node(new_node)
            for node in self.nodes:
                if node == new_node:
                    continue
                edge = Edge(node, new_node, random.randint(1, 6))
                self.add_edge(edge)

        self.adj_matrix = self.build_adj_matrix()
        
    def get_edge_cost(self, node1: PickupNode, node2: PickupNode) -> int:
        i = self.nodes.index(node1)
        j = self.nodes.index(node2)

        return self.adj_matrix[i][j]

