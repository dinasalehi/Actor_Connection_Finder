from collections import deque
import random
from graph import neighbors_for_person,build_graph,load_data


def calculate_distances(graph, landmark):
    """
    Calculate the shortest distances from a landmark to all reachable actors.

    Uses Breadth-First Search (BFS) to calculate the minimum number
    of connections between the landmark and each reachable actor.

    Returns a dictionary mapping each actor ID to its distance.
    """

    distances = {landmark: 0}
    frontier=deque([landmark])
    while frontier:
        person_id = frontier.popleft()

        for neighbor_id in graph[person_id]:
            if neighbor_id not in distances:
                distances[neighbor_id] = distances[person_id] + 1
                frontier.append(neighbor_id)
    return distances


def build_landmark_distance(graph,landmarks):
    """
    Calculate and store the distances from each landmark to all reachable actors.

    Returns a nested dictionary where each landmark ID maps to
    a dictionary of actor IDs and their corresponding distances.
    """

    landmark_distance={}
    for landmark in landmarks:
        distance=calculate_distances(graph,landmark)
        landmark_distance[landmark]=distance
    return landmark_distance    



def select_landmarks(graph,number_of_landmarks):
    """
    Automatically select landmarks using the Farthest-First strategy.

    Selects an initial landmark randomly, then repeatedly chooses
    the actor whose distance to the nearest selected landmark is greatest.

    Returns a list of selected actor IDs.
    """

    landmarks = [random.choice(list(graph.keys()))]   


    distances=calculate_distances(graph,landmarks[0])
    min_distances={}

    for person_id,distance in distances.items():
        min_distances[person_id]=distance

    while len(landmarks) < number_of_landmarks:

        distances = calculate_distances(graph, landmarks[-1])

        for person_id, distance in distances.items():
            min_distances[person_id] = min(min_distances[person_id],distance)   
        next_landmark=max(min_distances,key=min_distances.get)
        landmarks.append(next_landmark)

    return landmarks

