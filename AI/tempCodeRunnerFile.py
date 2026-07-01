graph = {
    'A' : ['B','C'],
    'B' : ['D','E'],
    'C' : ['F'],
    'D' : [ ],
    'E' : ['F'],
    'F' : []
}
Visited = set()
def dfs(node):
    if node not in Visited:
        print(node,end=" ")
        Visited.add(node)
        for neighbour in graph[node]:
            dfs(neighbour)
            print("DFS Triversal String from node A: ")
dfs('A')
