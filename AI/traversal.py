graph =[
[0,10,15,20],
[10,0,35,25],
[15,35,0,30],
[20,25,30,0]
]
num_ctites = len(graph)
Start = 0
visited = [False]*num_ctites
visited[Start] = True
path = [Start]
total_distance = 0
Current_city = Start

for _ in range(num_ctites - 1):
    nearest_city = None
    min_distance = float('inf')
    for city in range(num_ctites):
        if not visited[city] and graph[Current_city][city] < min_distance:
            min_distance = graph[Current_city][city]
            nearest_city = city
    path.append(nearest_city)
    total_distance += min_distance
    visited[nearest_city] = True
    Current_city = nearest_city
    total_distance += graph[Current_city][Start]
path.append(Start)
print("Path:",  path)
print("Total Distance:", total_distance)