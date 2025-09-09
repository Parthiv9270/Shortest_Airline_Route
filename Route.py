
from flask import Flask, render_template, request
import pandas as pd
import heapq
from mpl_toolkits.basemap import Basemap
import matplotlib.pyplot as plt

# Load data
airport = pd.read_csv("Full_Merge_of_All_Unique Airports.csv")
airline = pd.read_csv("Updated_Airline_Routes.csv")

# Clean up data
airline.pop("Airline ID")
airline = airline.drop_duplicates(ignore_index=True)

app = Flask(__name__)

# Build graph
def create_graph():
    g = {}
    for i in range(airline["Departure"].count()):
        dep = airline._get_value(i, "Departure")
        dest = airline._get_value(i, "Destination")
        dist = airline._get_value(i, "distance")
        if dep not in g:
            g[dep] = [(dest, dist)]
        else:
            g[dep].append((dest, dist))
    return g

# Dijkstra’s algorithm
def dijkstra(graph, start, goal):
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    visited = set()
    pq = [(0, start)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        if current_node in visited:
            continue
        visited.add(current_node)

        if current_node == goal:
            break

        if current_node in graph:
            for neighbor, weight in graph[current_node]:
                distance = current_dist + weight
                if distance < distances.get(neighbor, float('inf')):
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(pq, (distance, neighbor))

    # Reconstruct path
    path = []
    node = goal
    while node is not None:
        path.insert(0, node)
        node = previous.get(node)

    if distances[goal] == float('inf'):
        return None, None
    return path, distances[goal]

# Draw map
def world_map(path, source_airport, destination_airport, cost):
    fig = plt.figure(figsize=(15, 10))
    m = Basemap(projection='mill',
                llcrnrlat=-60, urcrnrlat=90,
                llcrnrlon=-180, urcrnrlon=180, resolution='c')

    m.drawcoastlines()
    m.drawcountries()
    m.drawstates()

    def get_coordinates(location):
        lon = airport[airport['ID'] == location]['Longitude'].values[0]
        lat = airport[airport['ID'] == location]['Latitude'].values[0]
        return lat, lon

    x2 = y2 = 0
    for i in range(len(path) - 1):
        lat1, lon1 = get_coordinates(path[i])
        lat2, lon2 = get_coordinates(path[i + 1])
        x1, y1 = m(lon1, lat1)
        x2, y2 = m(lon2, lat2)

        m.drawgreatcircle(lon1, lat1, lon2, lat2, color='green', linewidth=1)
        m.plot(x1, y1, 'bo', markersize=3, label=path[i])
    m.plot(x2, y2, 'bo', markersize=3, label=path[-1])

    x1, y1 = get_coordinates(path[0])
    x1, y1 = m(y1, x1)
    plt.text(x1, y1, path[0], fontsize=8, ha='right', color='red')

    plt.text(x2, y2, path[-1], fontsize=8, ha='left', color='red')

    plt.title(f'{source_airport.title()} to {destination_airport.title()}, Total Distance: {round(cost, 2)} KM')
    plt.legend()
    plt.show()

# Route checker
def check_for_path(source_airport, destination_airport):
    if "airport" not in source_airport.lower():
        source_airport += " airport"
    if "airport" not in destination_airport.lower():
        destination_airport += " airport"

    src_id = airport[airport["Label"].str.lower() == source_airport.lower()]["ID"]
    des_id = airport[airport["Label"].str.lower() == destination_airport.lower()]["ID"]

    if not src_id.empty and not des_id.empty:
        g = create_graph()
        path, cost = dijkstra(g, src_id.values[0], des_id.values[0])
        if path is None:
            output_data = f"No path found from {source_airport} to {destination_airport}"
        else:
            output_data = f"The shortest route from {source_airport.title()} to {destination_airport.title()} is: {path}, Distance: {round(cost, 2)} KM"
            world_map(path, source_airport, destination_airport, cost)
    elif src_id.empty:
        output_data = f"Airport with {source_airport.title()} is not present"
    else:
        output_data = f"Airport with {destination_airport.title()} is not present"

    return output_data

# Flask routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_form', methods=['POST'])
def process_form():
    try:
        source_airport = request.form['source_airport']
        destination_airport = request.form['destination_airport']
        output_data = check_for_path(source_airport, destination_airport)
        if "not present" in output_data:
            raise Exception
        return render_template('index.html',
                               source_airport=source_airport,
                               destination_airport=destination_airport,
                               output_data=output_data)
    except Exception:
        error_message = "Please enter valid airports."
        return render_template('index.html',
                               output_data=output_data,
                               error_message=error_message)

if __name__ == '__main__':
    app.run(debug=True)

