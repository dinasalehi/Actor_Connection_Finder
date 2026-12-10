import time

from django.http import JsonResponse
from django.shortcuts import render

from graph import load_data, build_graph, people, movies
from landmarks import select_landmarks, build_landmark_distance
from search import Bfs_Algorithm, Greedy_Search_Algorithm, A_Star_Algorithm

# Heavy work is done once, when the server starts.
load_data()
graph = build_graph()
landmark_distance = build_landmark_distance(graph, select_landmarks(graph, 5))

ALGORITHMS = {
    "bfs": lambda s, t: Bfs_Algorithm(s, t),
    "astar": lambda s, t: A_Star_Algorithm(s, t, landmark_distance),
    "greedy": lambda s, t: Greedy_Search_Algorithm(s, t, landmark_distance),
}


def index(request):
    return render(request, "finder/index.html")


def actors(request):
    items = [
        {"id": pid, "name": p["name"], "birth": p["birth"]}
        for pid, p in people.items()
    ]
    items.sort(key=lambda a: a["name"].lower())
    return JsonResponse(items, safe=False)


def find_path(request):
    source = request.GET.get("source", "")
    target = request.GET.get("target", "")
    algorithm = request.GET.get("algorithm", "bfs")

    if source not in people or target not in people:
        return JsonResponse({"error": "Invalid actor selected."}, status=400)
    if algorithm not in ALGORITHMS:
        return JsonResponse({"error": "Invalid algorithm."}, status=400)

    started = time.perf_counter()
    path = ALGORITHMS[algorithm](source, target)
    elapsed_ms = (time.perf_counter() - started) * 1000

    if path is None:
        return JsonResponse({"found": False, "ms": round(elapsed_ms, 2)})

    nodes = [{"id": source, "name": people[source]["name"]}]
    steps = []
    for movie_id, person_id in path:
        movie = movies[movie_id]
        steps.append({"title": movie["title"], "year": movie["year"]})
        nodes.append({"id": person_id, "name": people[person_id]["name"]})

    return JsonResponse({
        "found": True,
        "degrees": len(path),
        "ms": round(elapsed_ms, 2),
        "nodes": nodes,
        "steps": steps,
    })
