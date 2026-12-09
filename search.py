from util import Node,QueueFrontier
import heapq
from graph import neighbors_for_person



def heuristic(person_id,target,landmark_distance):
    """
    Estimate the distance between an actor and the target using landmarks.

    Uses the maximum absolute difference between their distances
    to shared reachable landmarks as a lower-bound estimate.

    Returns 0 if no shared reachable landmarks are available.
    """

    estimates=[]
    for landmark,distance in landmark_distance.items():
        if person_id in distance and target in distance:
            estimate=abs(distance[person_id]-(distance[target]))
            estimates.append(estimate)
    return max(estimates,default=0)



def Bfs_Algorithm(source, target):
    """
    Returns the shortest list of (movie_id, person_id) pairs
    that connect the source to the target.

    If no possible path, returns None.
    """
    if source == target:
        return []

    start=Node(source,None,None)
    frontier=QueueFrontier()
    explored=set()
    frontier.add(start)

    while not frontier.empty():
        node=frontier.remove()
        explored.add(node.state)

        for movie_id , actor_id in neighbors_for_person(node.state):
            if not frontier.contains_state(actor_id) and actor_id not in explored:
                child=Node(actor_id,node,movie_id)
                if actor_id == target:
                    path=[]
                    while child.parent is not None:
                        path.append((child.action,child.state))
                        child=child.parent
                    path.reverse()    
                    return path
                frontier.add(child)
    return None



def Greedy_Search_Algorithm(source,target,landmark_distance):
    """
    Find a path between two actors using Greedy Best-First Search.

    Prioritizes nodes based on their heuristic distance to the target.
    Uses landmark distances to estimate which actors are closer to the target.

    Returns the path if one is found, or None if no path exists.
    """
    
    start=Node(source,None,None)
    frontier=[]
    counter=0
    explored_set=set()
    priority=heuristic(source,target,landmark_distance)
    heapq.heappush(frontier,(priority,counter,start))
 

    while frontier:
        priority,counter,node=heapq.heappop(frontier)
        explored_set.add(node.state)
        if node.state == target:
            path=[]
            child=node
            while child.parent is not None:
                path.append((child.action,child.state))
                child=child.parent
            path.reverse()    
            return path
        
        for movie_id , actor_id in neighbors_for_person(node.state):

            if actor_id in explored_set:
                continue

            child=Node(actor_id,node,movie_id)
            priority=heuristic(actor_id,target,landmark_distance)
            counter+=1
            heapq.heappush(frontier,(priority,counter,child))

    return None
def A_Star_Algorithm(source,target,landmark_distance):
    
    start=Node(source,None,None)
    frontier=[]
    counter=0
    explored_set=set()
 
    g_score={start.state:0}
    f_score={source: g_score[start.state]+heuristic(source,target,landmark_distance)}
    heapq.heappush(frontier,(f_score[source],counter,start))



    while frontier:
        priority,counter,node=heapq.heappop(frontier)
        explored_set.add(node.state)
        if node.state == target:
            path=[]
            child=node
            while child.parent is not None:
                path.append((child.action,child.state))
                child=child.parent
            path.reverse()    
            return path
        
        for movie_id , actor_id in neighbors_for_person(node.state):

            if actor_id in explored_set:
                continue

            temp_g_score=g_score[node.state]+1

            if temp_g_score <g_score.get(actor_id,float("inf")):

                g_score[actor_id]=temp_g_score
                f_score[actor_id]=temp_g_score+heuristic(actor_id,target,landmark_distance)

                counter+=1
                child=Node(actor_id,node,movie_id)

                heapq.heappush(frontier,(f_score[actor_id],counter,child))
    return None

