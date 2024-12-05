import grand_tour as gt

sum_total = 0
iteration = 1000
for i in range(iteration):
    # paramètre d'instanciation du TOP
    N = 450
    seed = i
    nodes, distance_matrix, adjusted_distance_matrix = gt.generate_top_instance(N, seed=seed)
    full_path, total_distance, total_score = gt.generate_profitable_path(nodes, distance_matrix, adjusted_distance_matrix)

    num_vehicles = 3
    vehicle_max_distance = 400

    vehicle_routes = gt.assign_vehicles_to_path(nodes, distance_matrix, full_path, num_vehicles, vehicle_max_distance)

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
    sum_total += score_total

average_score = sum_total/iteration


print(f"Moyenne des scores : {average_score}")
