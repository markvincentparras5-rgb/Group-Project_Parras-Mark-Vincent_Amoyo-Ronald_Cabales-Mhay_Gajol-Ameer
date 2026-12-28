from collections import deque

# MUNICIPALITY ROUTE FINDER
# Lapinig, Northern Samar

graph = {
    
    "Brgy. Imelda": [
        "RHU"
    ],
    "RHU": [
        "Lapinig Central Elementary School",
        "Brgy. Imelda"
    ],

    "Lapinig Central Elementary School": [
        "RHU",
        "Lapinig Port"
    ],

    "Lapinig Port": [
        "Lapinig Central Elementary School",
        "Public Market"
    ],

    "Public Market": [
        "Lapinig Port",
        "Lapinig Del Sur",
        "Municipal Plaza"
    ],

    "Lapinig Del Sur": [
        "Public Market",
        "Municipal Plaza",
        "Municipal Hall"
    ],

    "Municipal Plaza": [
        "Public Market",
        "Lapinig Del Sur",
        "Municipal Hall",
        "Church"
    ],

    "Municipal Hall": [
        "Municipal Plaza",
        "Church",
        "Lapinig Del Norte"
    ],

    "Church": [
        "Municipal Hall",
        "Municipal Plaza",
        "Lorenzo S. Menzon A.I. School"
    ],

    "Lorenzo S. Menzon A.I. School": [
        "Church",
        "Police Station"
    ],

    "Police Station": [
        "Lorenzo S. Menzon A.I. School",
        "Lapinig Del Norte"
    ],

    "Lapinig Del Norte": [
        "Police Station",
        "Municipal Hall",
        "Sabang Beach",
        "Lapinig Del Norte Barangay Hall"
    ],

    "Sabang Beach": [
        "Lapinig Del Norte",
        "Brgy. Potong Del Sur"
    ],

    "Brgy. Potong Del Sur": [
        "Sabang Beach",
        "Brgy. Potong Del Norte"
    ],

    "Brgy. Potong Del Norte": [
        "Brgy. Potong Del Sur",
        "Brgy. Alang-Alang",
        "Lapinig Del Norte Barangay Hall"
    ],

    "Brgy. Alang-Alang": [
        "Brgy. Potong Del Norte",
        "Lapinig Del Norte Barangay Hall"
    ]
}



def bfs(start, destination):

    queue = deque([[start]])
    visited = set()

    while queue:

        path = queue.popleft()
        location = path[-1]

        if location == destination:
            return path

        if location not in visited:

            visited.add(location)

            for neighbor in graph[location]:

                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append(new_path)

    return None



def dfs(start, destination):

    stack = [[start]]
    visited = set()

    while stack:

        path = stack.pop()
        location = path[-1]

        if location == destination:
            return path

        if location not in visited:

            visited.add(location)

            for neighbor in reversed(graph[location]):

                if neighbor not in visited:
                    new_path = path + [neighbor]
                    stack.append(new_path)

    return None


def display_locations():

    print("\n========== AVAILABLE LOCATIONS ==========")

    for number, location in enumerate(graph, start=1):
        print(f"{number}. {location}")



def main():

    print("========================================")
    print("        MUNICIPALITY OF LAPINIG")
    print("            ROUTE FINDER")
    print("       LAPINIG, NORTHERN SAMAR")
    print("========================================")

    while True:

        display_locations()


        try:
            start_number = int(input("\nEnter Starting Point (number): "))

            locations = list(graph.keys())

            if start_number < 1 or start_number > len(locations):
                print("\nInvalid starting point!")
                continue

            start = locations[start_number - 1]

        except ValueError:
            print("\nPlease enter a valid number!")
            continue


        try:
            destination_number = int(input("Enter Destination (number): "))

            if destination_number < 1 or destination_number > len(locations):
                print("\nInvalid destination!")
                continue

            destination = locations[destination_number - 1]

        except ValueError:
            print("\nPlease enter a valid number!")
            continue

        print("\nStarting Point:", start)
        print("Destination:", destination)


        print("\n========== CHOOSE ALGORITHM ==========")
        print("1. BFS (Breadth-First Search)")
        print("2. DFS (Depth-First Search)")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            route = bfs(start, destination)
            algorithm = "BFS (Breadth-First Search)"

        elif choice == "2":

            route = dfs(start, destination)
            algorithm = "DFS (Depth-First Search)"

        else:

            print("\nInvalid algorithm choice!")
            continue


        print("\n========================================")

        if route:

            print("Algorithm Used:", algorithm)
            print("\nRoute Found:")

            for number, location in enumerate(route, start=1):
                print(f"{number}. {location}")

            print("\nTotal Locations:", len(route))
            print("Total Edges:", len(route) - 1)

        else:

            print("\nNo route exists between these locations.")

        print("========================================")


        again = input("\nFind another route? (yes/no): ").lower()

        if again != "yes":

            print("\nThank you for using Lapinig Municipality Route Finder!")
            break


main()

