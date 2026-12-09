# Actor Connection Finder

### An Extended Version of CS50 AI's Degrees Project

A Python-based graph search project that finds connections between actors based on movies they have appeared in together, with a Django web interface for exploring the results.

This project is an extended version of the **Degrees** project from [CS50's Introduction to Artificial Intelligence with Python](https://cs50.harvard.edu/ai/).

The original project uses graph theory and Breadth-First Search (BFS) to find the shortest path between two actors. This extended version introduces additional graph algorithms, landmark-based distance calculations, heuristic search strategies, and a web page where you can pick two actors and compare the algorithms.

---

## Project Overview

The project represents actors as nodes in an undirected graph.

Two actors are connected if they have appeared in at least one movie together. Each connection (edge) is associated with a movie.

Given two actors, the program attempts to find a path connecting them through their shared movies.

In addition to the original BFS approach, this project explores heuristic-based search algorithms to improve the search process.

### Example

In the graph below, Actor A and Actor D are connected through two different paths. Each edge is labeled with the movie the two actors appeared in together:

<p align="center">
  <img src="docs/images/diagram.png" alt="Actor connection graph example" width="800">
</p>

- **Path 1:** Actor A → Movie 1 → Actor B → Movie 2 → Actor C → Movie 3 → Actor D (3 movies)
- **Path 2:** Actor A → Movie 4 → Actor E → Movie 5 → Actor D (2 movies)

BFS returns Path 2, since it is the shortest path.

## Web Interface

The project includes a web page built with **Django**. Choose a first and a second actor, pick a search algorithm (BFS, A*, or Greedy), and the page shows the chain of movies that connects them as a timeline, together with the number of steps and the search time.

<p align="center">
  <img src="docs/images/web-interface.png" alt="Web interface showing a connection between two actors" width="800">
</p>

How it works:

- The Django view loads the dataset, builds the graph, and calculates landmark distances once, when the server starts.
- The page loads the actor list from `/api/actors` and requests a path from `/api/path`.
- The search algorithms in `search.py` are reused as they are; the web layer only calls them.

## Features

- Build an undirected actor collaboration graph.
- Find actors who appeared in the same movies.
- Calculate shortest distances using BFS.
- Automatically select landmarks using the Farthest-First strategy.
- Calculate and store distances from multiple landmarks.
- Estimate distances between actors using a landmark-based heuristic.
- Find actor connections using Greedy Best-First Search.
- Implement A* Search as an additional pathfinding strategy.
- Explore connections in a Django web interface, with a choice of algorithm.
- Test the core modules with pytest.

## Algorithms

### 1. Breadth-First Search (BFS)

BFS explores the graph level by level and guarantees finding the shortest path in an unweighted graph.

It is used for:
- Finding connections between actors.
- Calculating distances from landmarks.

### 2. Landmark Selection

The project uses the Farthest-First strategy to automatically select landmarks.

The algorithm repeatedly selects the actor whose distance to the nearest previously selected landmark is greatest.

The goal is to distribute landmarks across the graph and provide useful distance information for heuristic calculations.

### 3. Landmark-Based Heuristic

The heuristic estimates the distance between an actor and a target using their distances to shared reachable landmarks.

It uses the following formula:

$$
h(x,t)=\max_{L\in Landmarks}|d(x,L)-d(t,L)|
$$

This estimate provides a lower bound on the actual distance in an undirected, unweighted graph when the relevant distances are available.

### 4. Greedy Best-First Search

Greedy Best-First Search prioritizes nodes based on their estimated distance to the target.

It uses the landmark-based heuristic to guide the search toward the destination.

Greedy Best-First Search does not guarantee the shortest path.

### 5. A* Search

A* combines the actual cost from the starting node with a heuristic estimate of the remaining distance.

Its evaluation function is:

$$
f(n)=g(n)+h(n)
$$

Where:
- $g(n)$: Cost from the source to the current node.
- $h(n)$: Estimated cost from the current node to the target.

The project includes A* as another approach to solving the actor connection problem.

---

## Project Structure

```text
Actor-Connection-Finder/
│
├── manage.py                 # Django entry point
├── config/                   # Django project settings and root URLs
│   ├── settings.py
│   └── urls.py
├── finder/                   # Django app (web interface)
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── finder/
│           └── index.html
│
├── main.py
├── graph.py
├── landmarks.py
├── search.py
├── util.py
│
├── data/
│   ├── small/
│   └── large/
│
├── docs/
│   └── images/
│       ├── diagram.png
│       └── web-interface.png
│
├── tests/
│   ├── test_graph.py
│   ├── test_landmarks.py
│   └── test_search.py
│
├── README.md
└── .gitignore
```

## Dataset

The project uses three CSV files:

| File | Description |
|---|---|
| `people.csv` | Actor information, including IDs and names |
| `movies.csv` | Movie information, including IDs and titles |
| `stars.csv` | Relationships between actors and movies |

Two dataset versions are supported:

- `small`: A smaller dataset for testing and development.
- `large`: A larger dataset for more extensive experiments.

> **Note:** The files in `data/large/` are too big for GitHub and are excluded via `.gitignore`. To use the large dataset, download it from the [CS50 AI Degrees project page](https://cs50.harvard.edu/ai/projects/0/degrees/) and place the three CSV files in `data/large/`.

## Technologies

- Python 3
- Django
- HTML, CSS, and JavaScript
- pytest
- Graph Theory
- Breadth-First Search
- A* Search
- Greedy Best-First Search
- Heuristic Search
- Priority Queues
- Landmark-Based Distance Estimation

## How to Run

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Actor-Connection-Finder
```

Install the dependencies:

```bash
pip install django pytest
```

### Command line

Run the program with the small dataset:

```bash
python main.py data/small
```

Run the program with the large dataset (after downloading it, see the note above):

```bash
python main.py data/large
```

### Web interface

Start the Django development server:

```bash
python manage.py runserver
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

The web interface reads the dataset set in `DATA_DIR` inside `graph.py` (`data/small` by default). With the large dataset, the actor list becomes very long, so the small dataset is recommended for the web page.

### Tests

Run the tests from the project root:

```bash
python -m pytest
```

## Project Goals

The main goal of this project is to explore different graph search strategies and investigate how landmark-based heuristics can guide search algorithms in large actor collaboration networks.

It also provides an opportunity to compare uninformed search (BFS) with informed search strategies (A* and Greedy Best-First Search), both from the command line and through the web interface.

## Acknowledgments

This project is based on the Degrees problem from **CS50's Introduction to Artificial Intelligence with Python**.

The original project and dataset provided the foundation for the extended implementation.
