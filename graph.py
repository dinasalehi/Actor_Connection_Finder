import csv
import sys
from pathlib import Path


BASE_DIR=Path(__file__).resolve().parent
DATA_DIR=BASE_DIR/"data"/"small"

people_file=DATA_DIR/"people.csv"
movies_file=DATA_DIR/"movies.csv"
stars_file=DATA_DIR/"stars.csv"

# Maps names to a set of corresponding person_ids
names = {}

# Maps person_ids to a dictionary of: name, birth, movies (a set of movie_ids)
people = {}

# Maps movie_ids to a dictionary of: title, year, stars (a set of person_ids)
movies = {}


def load_data():
    """
    Load data from CSV files into memory.
    """
    # Load people
    with open(f"{people_file}", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            people[row["id"]] = {
                "name": row["name"],
                "birth": row["birth"],
                "movies": set()
            }
            if row["name"].lower() not in names:
                names[row["name"].lower()] = {row["id"]}
            else:
                names[row["name"].lower()].add(row["id"])

    # Load movies
    with open(f"{movies_file}", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    # Load stars
    with open(f"{stars_file}", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])
            except KeyError:
                pass

def person_id_for_name(name):
    """
    Returns the IMDB id for a person's name,
    resolving ambiguities as needed.
    """
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]


def neighbors_for_person(person_id):
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person.
    """
    movie_ids = people[person_id]["movies"]
    neighbors = set()
    for movie_id in movie_ids:
        for person_id in movies[movie_id]["stars"]:
            neighbors.add((movie_id, person_id))

    return neighbors


def build_graph():
    """
    Build an undirected graph representing connections between actors.

    Each actor is represented as a node, and an edge connects two actors
    if they appeared in the same movie.
    """
    graph={}
    
    for name, person_ids in names.items():

        for person_id in person_ids:
            graph[person_id]=set()

            for movie_id, neighbor_id in neighbors_for_person(person_id):
                graph[person_id].add(neighbor_id)

    return graph


def main():
    print(BASE_DIR)
    print(people_file)
    print(movies_file)
    print(stars_file)
    load_data()

if __name__ =="__main__":
    main()