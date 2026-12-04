# CS 5200 Analysis of Algorithms Project

This Repository is dedicated to my course project for CS 5200 **Analysis of Algorithms**, which is about finding algorithms for a given problem. I am doing this with other teammates


# Problem

Our Problem is a resource-constrainted routing problem.
There is a forest of trees with varying fruits with different value. So each tree has a value, and weight. Paths connecting the trees have a cost (distance). Each tree connects to every other tree (complete graph). We have a starting energy budget and weight budget. From a starting node we will try to maximize value while still being able to return to the starting node without running out of energy (edges cost energy). 

-   Graph: Fully connected, weighted, undirected
-   Nodes: Each contain a value and weight, not required to pick up
-   Edges: Energy cost
-   Storage: Maximum weight capacity
-   Objective: Maximize collected value from a starting node, ending on the same starting node (and find its path)

## How to use the project

	Clone the repo
	create a python virtual enviorment
	use the requirements.txt for the library or just pip install PyQt8
	Run GraphVisualizer.py