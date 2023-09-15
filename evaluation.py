import networkx as nx
import math

# Calculate the total weight of all edges - Cost
def calculate_cost(G):
    cost = sum(weight for _, _, weight in G.edges(data='weight'))
    MST = nx.algorithms.minimum_spanning_tree(G)
    cost_MST = sum(weight for _, _, weight in MST.edges(data='weight'))
    norm_cost = cost_MST / cost
    return cost, norm_cost

# complexity
def calculate_complexity(G):
    N = G.number_of_nodes()
    A = G.number_of_edges()
    return A/N 

# density
def calculate_density(cost, area):
    return cost/ area

def calculate_extensiveness(cost, population):
    extensiveness = cost/ population
    norm_extensiveness = 1-1/extensiveness
    return norm_extensiveness, extensiveness

# usage
def calculate_usage(users, population):
    return users/population

# efficiency
def calculate_efficiency(G):
    N = G.number_of_nodes()
    shortest_paths = dict(nx.all_pairs_dijkstra_path_length(G, weight='weight'))
    eps = 0
    for lengths in shortest_paths.values():
        for length in lengths.values():
            if length != 0:
                eps += 1 / length
    E = (1/(N*(N-1))) * eps
    return E

# robustness
def calculate_robustness(G):
    shortest_paths = dict(nx.all_pairs_dijkstra_path_length(G, weight='weight'))
    original_sum = sum(length for lengths in shortest_paths.values() for length in lengths.values())
    original_sums = []
    removed_sums = []
    for node in G.nodes():
        G_removed = G.copy()
        G_removed.remove_node(node)
        removed_path_lengths = dict(nx.all_pairs_shortest_path_length(G_removed))
        removed_sum = sum(length for lengths in removed_path_lengths.values() for length in lengths.values())
        original_sums.append(original_sum)
        removed_sums.append(removed_sum)
    CA = sum(removed_sums)/sum(original_sums)
    return CA

def calculate_score(args):
    product = 1.0
    for score in args:
        product *= score
    geometric_mean = math.pow(product, 1.0 / len(args))
    return geometric_mean
