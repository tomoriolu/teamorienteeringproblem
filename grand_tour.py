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

    N = len(nodes)

    xs = [node['x'] for node in nodes]
    ys = [node['y'] for node in nodes]
    scores = [node['score'] for node in nodes]
    
    distance_matrix = [
        [
            math.hypot(xs[i] - xs[j], ys[i] - ys[j])
            for j in range(N)
        ]
        for i in range(N)
    ]

    adjusted_distance_matrix = [
        [
            (distance_matrix[i][j] / (scores[j] + epsilon)) if i != j else float('inf')
            for j in range(N)
        ]
        for i in range(N)
    ]
    
    return nodes, distance_matrix, adjusted_distance_matrix

def generate_profitable_path(nodes, distance_matrix, adjusted_distance_matrix):
    N = len(nodes)
    start_node = 0
    end_node = N - 1 
    
    current_node = start_node
    visited = [False] * N
    visited[current_node] = True
    path = [current_node]
    total_distance = 0
    total_score = 0

    while True:
        unvisited_nodes = [i for i in range(N) if not visited[i]]
        if not unvisited_nodes:
            break

        next_node = min(
            unvisited_nodes,
            key=lambda i: adjusted_distance_matrix[current_node][i]
        )

        visited[next_node] = True
        path.append(next_node)
        total_distance += distance_matrix[current_node][next_node]
        total_score += nodes[next_node]['score']
        current_node = next_node

    if current_node != end_node:
        total_distance += distance_matrix[current_node][end_node]
        path.append(end_node)
        visited[end_node] = True
    # if opt == True:
    #     path, total_score = two_opt(distance_matrix, path, total_score)
    return path, total_distance, total_score


# def two_opt(D, S, score):
#     print("Début de la procédure 2-opt")
    
#     n = len(S)
#     improved = True
#     max_iterations = 100000 # Limite pour éviter une boucle infinie
#     iterations = 0
    

#     while improved and iterations < max_iterations:
#         improved = False
#         min_delta = math.inf
#         pair = None
        
#         while improved == False:
#             # Parcourir toutes les paires d'arêtes non contiguës
#             for i in range(n - 1):  # Première arête (u, x)
#                 for j in range(i + 2, n):  # Deuxième arête (v, y)
#                     # Éviter les arêtes contiguës ou qui bouclent sur le début de la tournée
#                     if j == n - 1 and i == 0:
#                         continue
#                     idI = S[i]
#                     idJ = S[j]  
#                     # u, x = S[i], S[i + 1]
#                     # v, y = S[j], S[(j + 1) % n]  # Boucle sur le début pour j+1
                    
#                     # Calcul du gain potentiel Δ
#                     delta = D[u][y] + D[v][x] - D[u][x] - D[v][y]
#                     if 
#                         # Mise à jour si un meilleur gain compatible  est trouvé
#                         if delta < min_delta:
#                             min_delta = delta
#                             pair = (i + 1, j)  # Indices où appliquer le croisement
            
#             # Si un gain est possible, effectuer le croisement
#             if min_delta < 0 and pair:
#                 i, j = pair
#                 #print(f"Amélioration trouvée : inverser entre {i} et {j}")
#                 # Inverser les villes entre i et j pour effectuer le croisement
#                 #S[i:j + 1] = reversed(S[i:j + 1])
#                 t=S[i:j+1]
#                 t.reverse()
#                 S[i:j+1]=t
#                 improved = True
#                 new_score = score + min_delta
#             iterations += 1
    
#     return S, score

def assign_vehicles_to_path(nodes, distance_matrix, path, num_vehicles, vehicle_max_distance):
    vehicle_routes = []
    N = len(nodes)
    start_node = 0
    end_node = N - 1

    current_vehicle = 1
    path_index = 0 
    while path_index < len(path) - 1 and current_vehicle <= num_vehicles:
        current_route = [start_node]
        current_distance = 0
        current_node = start_node
        current_score = 0
        while path_index < len(path) - 1:
            next_node = path[path_index + 1]
            distance_to_next = distance_matrix[current_node][next_node]
            distance_to_end = distance_matrix[next_node][end_node]

            if current_distance + distance_to_next + distance_to_end <= vehicle_max_distance:
                current_route.append(next_node)
                current_distance += distance_to_next
                current_node = next_node
                path_index += 1
                current_score += nodes[next_node]['score']
            else:
                distance_to_end_from_current = distance_matrix[current_node][end_node]
                current_route.append(end_node)
                current_distance += distance_to_end_from_current
                vehicle_routes.append({
                    'vehicle_id': current_vehicle,
                    'route': current_route,
                    'distance': current_distance,
                    'score' : current_score,
                })
                current_vehicle += 1
                break

        else:
            if current_node != end_node:
                distance_to_end_from_current = distance_matrix[current_node][end_node]
                current_route.append(end_node)
                current_distance += distance_to_end_from_current
            vehicle_routes.append({
                'vehicle_id': current_vehicle,
                'route': current_route,
                'distance': current_distance
            })
            current_vehicle += 1
            break 

    return vehicle_routes

# paramètre d'instanciation du TOP
N = 80
seed = 68
nodes, distance_matrix, adjusted_distance_matrix = generate_top_instance(N, seed=seed)
full_path, total_distance, total_score = generate_profitable_path(nodes, distance_matrix, adjusted_distance_matrix)

num_vehicles = 3
vehicle_max_distance = 300

vehicle_routes = assign_vehicles_to_path(nodes, distance_matrix, full_path, num_vehicles, vehicle_max_distance)

visited_nodes = set()
for vehicle in vehicle_routes:
    visited_nodes.update(vehicle['route'])

unvisited_nodes = set(full_path) - visited_nodes

distance_total = 0
score_total = 0
for vehicle in vehicle_routes:
    route_ids = [nodes[i]['id'] for i in vehicle['route']]
    print(f"Véhicule {vehicle['vehicle_id']} route: {route_ids}, Distance: {vehicle['distance']}")
    distance_total += vehicle['distance']
    score_total += vehicle['score']
print(f"Score Total: {score_total}")
print(f"Distance total: {distance_total}")
    
# matplotlib
x_coords = [node['x'] for node in nodes]
y_coords = [node['y'] for node in nodes]
scores = [node['score'] for node in nodes]

base_size = 50
sizes = [base_size + score for score in scores]

colors = ['blue'] * N
colors[0] = 'green'
colors[N-1] = 'red'

plt.figure(figsize=(10, 8))
plt.scatter(x_coords, y_coords, s=sizes, c=colors, alpha=0.6, edgecolors='k')

for node in nodes:
    plt.text(node['x'] + 0.5, node['y'] + 0.5, f"{node['score']}", fontsize=9)

color_cycle = plt.cm.get_cmap('tab10', num_vehicles).colors
for vehicle in vehicle_routes:
    route = vehicle['route']
    route_indices = route
    route_x = [nodes[i]['x'] for i in route_indices]
    route_y = [nodes[i]['y'] for i in route_indices]
    vehicle_color = color_cycle[(vehicle['vehicle_id'] - 1) % num_vehicles]
    plt.plot(route_x, route_y, color=vehicle_color, linestyle='-', linewidth=2, label=f"Véhicule {vehicle['vehicle_id']}")
    

# legende
legend_elements = [
    Line2D([0], [0], marker='o', color='w', label='Départ',
           markerfacecolor='green', markersize=10),
    Line2D([0], [0], marker='o', color='w', label='Arrivée',
           markerfacecolor='red', markersize=10),
    Line2D([0], [0], marker='o', color='w', label='Clients',
           markerfacecolor='blue', markersize=10),
] + [Line2D([0], [0], color=color_cycle[i], lw=2, label=f"Véhicule {i+1}") for i in range(len(vehicle_routes))]

plt.legend(handles=legend_elements, loc='upper right')

plt.xlabel('Coordonnée X')
plt.ylabel('Coordonnée Y')
plt.title(f"Instance 'grand tour' naïve TOP avec {num_vehicles} véhicules et L = {vehicle_max_distance} (seed={seed})")
plt.grid(True)
plt.tight_layout()
plt.show()

