class Graph:
    def __init__(self):
        self.nodes = []
        self.edges = []
    def add_node(self, value):
        if value not in self.nodes:
            self.nodes.append(value)
    def add_edge(self, from_node, to_node):
        if from_node in self.nodes and to_node in self.nodes:
            if (from_node, to_node) not in self.edges:
                self.edges.append((from_node, to_node))
    def get_neighbors(self, node):
        neighbors = []
        for edge in self.edges:
            if edge[0] == node:
                neighbors.append(edge[1])
        return neighbors
    def dfs(self, start, visited=None):
        if visited is None:
            visited = []
        visited.append(start)
        print(start)
        for neighbor in self.get_neighbors(start):
            if neighbor not in visited:
                self.dfs(neighbor, visited)
    def bfs(self, start):
        visited = []
        queue = [start]
        while len(queue) > 0:
            node = queue.pop(0)
            if node not in visited:
                print(node)
                visited.append(node)
                for neighbor in self.get_neighbors(node):
                    if neighbor not in visited and neighbor not in queue:
                        queue.append(neighbor)
graph = Graph()
for node in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]:
    graph.add_node(node)
graph.add_edge("A", "B")
graph.add_edge("A", "C")
graph.add_edge("A", "D")
graph.add_edge("C", "D")
graph.add_edge("D", "F")
graph.add_edge("D", "E")
graph.add_edge("B", "F")
graph.add_edge("B", "I")
graph.add_edge("F", "G")
graph.add_edge("G", "E")
graph.add_edge("G", "J")
graph.add_edge("E", "H")
graph.add_edge("H", "J")
graph.add_edge("J", "I")
print("DFS обход:")
graph.dfs("A")
print("\nBFS обход:")
graph.bfs("A")