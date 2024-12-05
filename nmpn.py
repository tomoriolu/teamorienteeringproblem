import random
import math
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

def generate_top_instance(N, coordinate_range=(0, 100), score_range=(10, 100), seed=None, epsilon=0.01):
    if seed is not None:
        random.seed(seed)
    nodes = [
        {
            'id': node_id,
            'x': round(random.uniform(*coordinate_range), 2),
            'y': round(random.uniform(*coordinate_range), 2),
            'score': 0 if node_id in [1, N] else random.randint(*score_range)
        }
        for node_id in range(1, N + 1)
    ]

    xs = [node['x'] for node in nodes]
    ys = [node['y'] for node in nodes]
    scores = [node['score'] for node in nodes]
    N = len(nodes)

    distance_matrix = [
        [
            math.hypot(xs[i] - xs[j], ys[i] - ys[j])
            for j in range(N)
        ]
        for i in range(N)
    ]

    adjusted_distance_matrix = [
        [
            (scores[j]/ (distance_matrix[i][j]+ epsilon)) if i != j else float('inf') # epsilon pour éviter les division par zero si i et j sont apparu au même endroit
            for j in range(N)
        ]
        for i in range(N)
    ]

    return nodes, distance_matrix, adjusted_distance_matrix

def generate_vehicle_route(vehicle_id, nodes, distance_matrix, adjusted_distance_matrix, visited, vehicle_max_distance):
    N = len(nodes)
    start_node = 0
    end_node = N - 1

    current_node = start_node
    route = [current_node]
    total_distance = 0
    total_score = 0

    while total_distance < vehicle_max_distance:
        unvisited_nodes = [i for i in range(N) if not visited[i] and i != end_node]
        if not unvisited_nodes:
            break

        next_node = max(
            unvisited_nodes,
            key=lambda i: adjusted_distance_matrix[current_node][i]
        )

        distance_to_next = distance_matrix[current_node][next_node]
        distance_to_end = distance_matrix[next_node][end_node]

        if total_distance + distance_to_next + distance_to_end <= vehicle_max_distance:
            route.append(next_node)
            total_distance += distance_to_next
            total_score += nodes[next_node]['score']
            visited[next_node] = True
            current_node = next_node
        else:
            break

    distance_to_end = distance_matrix[current_node][end_node]
    if total_distance + distance_to_end <= vehicle_max_distance:
        route.append(end_node)
        total_distance += distance_to_end
    else:
        route.append(end_node)
        total_distance += distance_to_end
    
    #structure d'un TSP de vehicule m
    vehicle_route = {
        'vehicle_id': vehicle_id,
        'route': route,
        'distance': total_distance,
        'score': total_score
    }
    return vehicle_route

# paramètre d'instanciation du graph
N = 80
seed = 68
nodes, distance_matrix, adjusted_distance_matrix = generate_top_instance(N, seed=seed)

# paramètre d'instanciation du TOP
num_vehicles = 3
vehicle_max_distance = 300

visited = [False] * N
visited[0] = True  # noeud départ d est tj considéré comme visité

vehicle_routes = []
for vehicle_id in range(1, num_vehicles + 1):
    vehicle_route = generate_vehicle_route(vehicle_id, nodes, distance_matrix, adjusted_distance_matrix, visited, vehicle_max_distance)
    vehicle_routes.append(vehicle_route)
    if all(visited):
        break

visited_nodes = set()
for vehicle in vehicle_routes:
    visited_nodes.update(vehicle['route'])

unvisited_nodes = set(range(N)) - visited_nodes

score_total = 0
for vehicle in vehicle_routes:
    route_ids = [nodes[i]['id'] for i in vehicle['route']]
    print(f"Véhicule {vehicle['vehicle_id']} route: {route_ids}, Distance: {vehicle['distance']:.2f}, Score: {vehicle['score']}")
    score_total += vehicle['score']
print(f"Score Total: {score_total}")

# visualisation matplotlib
x_coords = [node['x'] for node in nodes]
y_coords = [node['y'] for node in nodes]
scores = [node['score'] for node in nodes]

base_size = 50
sizes = [base_size + score for score in scores]

colors = ['blue'] * N
colors[0] = 'green' #départ d
colors[N-1] = 'red' #arrivée a

plt.figure(figsize=(10, 8))
plt.scatter(x_coords, y_coords, s=sizes, c=colors, alpha=0.6, edgecolors='k')

for node in nodes:
    plt.text(node['x'] + 0.5, node['y'] + 0.5, f"{node['score']}", fontsize=9)

color_cycle = plt.cm.get_cmap('tab10', num_vehicles).colors

for vehicle in vehicle_routes:
    route_indices = vehicle['route']
    route_x = [nodes[i]['x'] for i in route_indices]
    route_y = [nodes[i]['y'] for i in route_indices]
    vehicle_color = color_cycle[(vehicle['vehicle_id'] - 1) % num_vehicles]
    plt.plot(route_x, route_y, color=vehicle_color, linestyle='-', linewidth=2, label=f"Véhicule {vehicle['vehicle_id']}")

legend_elements = [
    Line2D([0], [0], marker='o', color='w', label='Départ',
           markerfacecolor='green', markersize=10),
    Line2D([0], [0], marker='o', color='w', label='Arrivée',
           markerfacecolor='red', markersize=10),
    Line2D([0], [0], marker='o', color='w', label='Clients',
           markerfacecolor='blue', markersize=10),
] + [Line2D([0], [0], color=color_cycle[i], lw=2, label=f"Véhicule {i+1}") for i in range(len(vehicle_routes))]

plt.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1, 0.5))



plt.xlabel('Coordonnée X')
plt.ylabel('Coordonnée Y')
plt.title(f'Instance PPVR naïve TOP avec {num_vehicles} véhicules et L = {vehicle_max_distance} (seed={seed})')
plt.grid(True)
plt.tight_layout()
plt.show()