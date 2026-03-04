class MachineNetwork:
    def __init__(self):
        # 1. Store the graph as an adjacency list (dictionary)
        self.machine_links = {}

    # 2. Add a machine (vertex)
    def add_machine(self, machine):
        if machine not in self.machine_links:
            self.machine_links[machine] = []

    # 3. Add a link (edge) between two machines (both directions)
    def add_link(self, m1, m2):
        # Make sure both machines exist
        self.add_machine(m1)
        self.add_machine(m2)

        # Add connection both ways (undirected graph)
        if m2 not in self.machine_links[m1]:
            self.machine_links[m1].append(m2)
        if m1 not in self.machine_links[m2]:
            self.machine_links[m2].append(m1)

    # 4. Print full network
    def print_network(self):
        print("Machine Network:")
        for machine in self.machine_links:
            print(f"{machine} -> {self.machine_links[machine]}")

    # 5. Print machines directly connected to a given machine
    def print_connected_machines(self, machine):
        if machine not in self.machine_links:
            print("Machine not found.")
        else:
            print(f"{machine} is connected to: {self.machine_links[machine]}")

    #Exercise 2: Breadth-First Search (BFS)
    def bfs(self, start):
        if start not in self.machine_links:
            print("Error: Machine does not exist.")
            return []

        visited = []
        queue = [start]

        while queue:
            current = queue.pop(0)

            if current not in visited:
                visited.append(current)

                # Add neighbors to queue
                for neighbor in self.machine_links[current]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        return visited

    # Exercise 3: Depth-First Search (DFS)
    def dfs(self, start):
        if start not in self.machine_links:
            print("Error: Machine does not exist.")
            return []

        visited = []
        stack = [start]

        while stack:
            current = stack.pop()

            if current not in visited:
                visited.append(current)

                # Add neighbors to stack
                for neighbor in reversed(self.machine_links[current]):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return visited




network = MachineNetwork()

network.add_link("Machine_A", "Machine_B")
network.add_link("Machine_A", "Machine_C")
network.add_link("Machine_B", "Machine_D")
network.add_link("Machine_C", "Machine_D")
network.add_link("Machine_C", "Machine_E")


network.print_network()
print()

network.print_connected_machines("Machine_C")
print()

print("BFS starting from Machine_A:")
print(network.bfs("Machine_A"))
print()

print("DFS starting from Machine_A:")
print(network.dfs("Machine_A"))