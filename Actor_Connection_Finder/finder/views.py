from django.shortcuts import render
from django.http import JsonResponse
import time
from graph import load_data, build_graph,names,people,movies
from landmarks import select_landmarks,build_landmark_distance
from search import A_Star_Algorithm,Bfs_Algorithm,Greedy_Search_Algorithm

# Loading data

load_data()
graph=build_graph()
landmark_distances=build_landmark_distance(graph,select_landmarks(graph,5))

# Defining Algorithms

ALGORITHMS={"a_star":lambda s,t:A_Star_Algorithm(s,t,landmark_distances),
            "greedy_search":lambda s,t:Greedy_Search_Algorithm(s,t,landmark_distances),
            "bfs":lambda s,t:Bfs_Algorithm(s,t)}


def index(request):
    render(request,'finder/index.html')


def actors(request):
    items=[
        {"id":pid,"name":p["name"],"birth":p["birth"]}for pid,p in people.items()
    ]
    items.sort(key=lambda a:a["name"].lower())
    JsonResponse(items,safe=False)


def find_path(request):
    source=request.GET.get("source","")
    target=request.GET.get("target","")
    algorithm=request.GET.get("algorithm","")

    if source  not in people or target not in people:
        return JsonResponse({"error":"Invalid actor selected"},status=400)

    started=time.perf_counter()
    path=ALGORITHMS[algorithm](source,target)
    elapsed_ms=(time.perf_counter-started)*1000

    if path is None:
        return JsonResponse({"found":False,"ms":round(elapsed_ms,2)})
    
    nodes=[
        {
            "id":people[source],
            "name":people[source]["name"]
        }
    ]

    steps=[]

    for movie_id,person_id in path:
        movie=movies[movie_id]
        steps.append({"title":movie["title"],"year":movie["title"]})
        nodes.append({"id":person_id,"name":people[person_id]["name"]})


    return JsonResponse({
        "found":True,
        "degrees":len(path),
        "ms":round(elapsed_ms,2),
        "nodes":nodes,
        "steps":steps
    })