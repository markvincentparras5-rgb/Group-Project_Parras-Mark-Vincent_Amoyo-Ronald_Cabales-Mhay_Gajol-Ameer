Municipality Route Finder
Lapinig, Northern Samar
1. Project Description
The Municipality Route Finder is a Python-based console application that helps users find routes between different locations in the Municipality of Lapinig, Northern Samar.
The system uses Graph Data Structure and two graph traversal algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS).
Users can select their starting point, destination, and preferred algorithm to find an available route.
2. Project Objectives
• To represent selected locations in Lapinig, Northern Samar using a graph.
• To implement BFS and DFS algorithms manually.
• To allow users to select a starting point and destination.
• To display the route between two selected locations.
• To handle invalid inputs and locations with no available route.
3. Technologies Used
• Python – Main programming language.
• Visual Studio Code – Code editor.
• Git – Version control.
• GitHub – Project repository.
• Google Maps – Location and road reference.
4. Graph Representation
The project uses an adjacency list to represent the municipality's locations and connections.
Each location represents a Node, while each road or connection between locations represents an Edge.
The graph is stored using a Python dictionary, where each key represents a location and its value contains the list of connected locations.
5. Algorithms Used
Breadth-First Search (BFS)
BFS explores nearby locations first before moving to farther locations. It uses a Queue data structure.
For an unweighted graph, BFS can find a route with the fewest edges.
Depth-First Search (DFS)
DFS explores one path as deeply as possible before going back and exploring another path. It uses a Stack data structure.
DFS can find a valid route, but it does not guarantee the shortest route.
6. System Features
• Displays the available locations.
• Allows users to select a starting point.
• Allows users to select a destination.
• Provides two algorithm choices: BFS and DFS.
• Displays the route found.
• Shows the total number of locations and edges in the route.
• Handles invalid starting points and destinations.
• Displays a message when no route exists.
• Allows users to search for another route.
7. How to Run the Program
1. Install Python on your computer.
2. Download or clone the project repository.
3. Open the project folder in Visual Studio Code.
4. Open the Python source code.
5. Run the program using the terminal:
6. python "Lapinig route.py"
7. Follow the instructions displayed in the console.
8. Sample Usage
1. Select a starting location from the available locations.
2. Enter the destination number.
3. Choose an algorithm: 
◦ 1 – BFS
◦ 2 – DFS
4. View the generated route.
5. Choose whether to search for another route.
9. Testing
The application can be tested using the following scenarios:
• Successful route search using BFS.
• Successful route search using DFS.
• Selecting the same starting point and destination.
• Entering an invalid starting point or destination.
• Entering an invalid algorithm choice.
• Testing locations with no available route.
10. Team Contributions
Each team member contributes to the development, testing, documentation, and presentation of the project.
The individual contributions are recorded in the project's contribution record.
11. Conclusion
The Municipality Route Finder demonstrates how graph data structures and traversal algorithms can be applied to a real-world routing problem.
Through BFS and DFS, users can explore possible routes between selected locations in Lapinig, Northern Samar.