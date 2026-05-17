def assign_orders(graph, riders, orders):
    print("\n=== Rider - Order Allocation ===")

    for oid, order_loc in orders.items():
        best_rider = None
        best_cost = float("inf")

        print(f"\nOrder {oid} at {order_loc}:")

        for rid, rider_loc in riders.items():
            dist = graph.dijkstra(rider_loc)
            cost = dist[order_loc]
            print(f"  Rider {rid} at {rider_loc} -> cost to {order_loc} = {cost}")

            if cost < best_cost:
                best_cost = cost
                best_rider = rid

        print(f"Assigned: Rider {best_rider} with cost {best_cost}")
