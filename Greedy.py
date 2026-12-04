from Graph import *

step = 0
## This file shows the greedy algroithm used to determine the best path for the graph

##This strategy is a greedy one, we check for every neighbor of the current node and pick the one with the smallest energy + wieght
## While iterating through the unvisted nodes, it iterates through every edge, so the time complexity is O(n^2) assumably
def smallestEnergyAndLowestWeight(energy_budget : int, weight_budget : int ,graph : Graph, start_idx : int):
    step = 0
    ## Mostly Set up
    unvisited_nodes : list[PickupNode] = graph.nodes.copy()

    energy_budget = energy_budget / 2 ## If our energy remaining is less than half of the energy budget, there is no garuantee we can make it to the start
    current_node_idx : int = start_idx
    weight_budget -= graph.nodes[start_idx].weight
    visited_nodes = [graph.nodes[start_idx]] ## This will be in order on when they're visited
    unvisited_nodes.remove(graph.nodes[start_idx])

    ##While there are still unvisited nodes
    while len(unvisited_nodes) > 0:
        node_to_add : PickupNode
        smallest_combo = 99999 ##Place holder, meant to represent infinity
        smallest_energy : int

        ##Check every edge for the current visited node
        for node in unvisited_nodes:
            idx = graph.nodes.index(node)
            energy = graph.adj_matrix[current_node_idx][idx]
            weight = graph.nodes[idx].weight
            

            ##if we can't go to the node, skip
            if energy_budget - energy < 0 or weight_budget - weight < 0:
                continue
                
            ## If the weight + energy combo is the smallest, this will be the next visited node
            if weight + energy < smallest_combo:
                smallest_combo = weight + energy
                smallest_energy = energy
                node_to_add = node

            ## we have two conditionals
            step += 2
                

        ## If we can afford to, travel to the next visited node
        if energy_budget - smallest_energy >= 0 and weight_budget - (smallest_combo - smallest_energy) >= 0:
            current_node_idx = graph.nodes.index(node_to_add)
            visited_nodes.append(node_to_add)
            unvisited_nodes.remove(node_to_add)
            energy_budget -= smallest_energy
            weight_budget -= (smallest_combo - smallest_energy)
        ##If we cannot afford to go to the node, our journy is done
        else: 
            break

        ## we have one conditionals
        step += 1
    
    print(step)
    graph.total_value = total_value(visited_nodes)
    
    return visited_nodes


def total_value(nodes : list[PickupNode]) -> int:
    total_val = 0
    for node in nodes:
        total_val += node.value
    return total_val