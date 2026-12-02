from Graph import *
from Greedy import *


import sys
from PyQt6.QtWidgets import QApplication, QWidget
# from app.main_window import MainWindow




## I was making a graph visualizer to help see the graph and the paths
# def main():
#     app = QApplication(sys.argv)
#     app.setApplicationName("Graph Visualizer")

#     window = QWidget()
#     window.show()

#     app.exec()

if __name__ == "__main__":
    # main()
  
    graph = Graph([], [])
    graph.generateRandomGraph(4)

    path = smallestEnergyAndLowestWeight(15, 10, graph, 0)

    str_path = "Path: "
    for node in path:
        str_path += node.name + " "

    print(str_path)
    # print(graph)
    