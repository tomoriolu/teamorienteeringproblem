import nmpn

iterate = 1000
sum_total = 0
for i in range(iterate):
    # paramètre d'instanciation du graph
    N = 150
    seed = i
    nodes, distance_matrix, adjusted_distance_matrix = nmpn.generate_top_instance(N, seed=seed)
    # paramètre d'instanciation du TOP
    num_vehicles = 3
    vehicle_max_distance = 400

    visited = [False] * N
    visited[0] = True  # noeud départ d est tj considéré comme visité

    vehicle_routes = []
    for vehicle_id in range(1, num_vehicles + 1):
        vehicle_route = nmpn.generate_vehicle_route(vehicle_id, nodes, distance_matrix, adjusted_distance_matrix, visited, vehicle_max_distance)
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
    sum_total += score_total

average_score = sum_total/iterate


print(f"Moyenne des scores : {average_score}")