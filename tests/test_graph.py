import pytest
from graph import load_data,people,movies,names,person_id_for_name,neighbors_for_person,build_graph

@pytest.fixture
def loaded_data():
    load_data()
    return people,movies,names


def test_load_data(loaded_data):
    people,movies,names=loaded_data

    assert len(people)>0

    assert len(movies)>0

    assert len(names)>0


def test_movies_data(loaded_data):

    people,movies,names=loaded_data

    for movie_id , movie in movies.items():
        assert "title" in movie
        assert "year" in movie
        assert "stars" in movie


def test_people_data(loaded_data):

    people,movies,names=loaded_data

    for person_id ,person in people.items():
        assert "name"  in person
        assert "birth" in person
        assert "movies" in person 


@pytest.mark.parametrize("name",["Kevin Bacon","Tom Hanks"])
def test_person_id_for_name(name,loaded_data):
    people,movies,names=loaded_data
    person_id=person_id_for_name(name)
    assert person_id is not None
    assert people[person_id]["name"] == name


def test_unkown_name(loaded_data):
    assert person_id_for_name("Not a real name") is None


@pytest.mark.parametrize("id",["200","193"])
def test_neighbors_for_person(id,loaded_data):
        people,movies,names=loaded_data
        neighbors=neighbors_for_person(id)
        assert len(neighbors) > 0

        for movie_id ,person_id in neighbors:
            assert movie_id in people[id]["movies"]
            assert person_id in people
            assert person_id in movies[movie_id]["stars"]

        for movie_id in people[id]["movies"]:
            assert (movie_id,id) in neighbors
            
    
def test_build_graph(loaded_data):
    people,movies,names=loaded_data
    graph=build_graph()

    assert graph.keys() == people.keys()

    for person_id,neighbor_ids in graph.items():
        for neighbor_id in neighbor_ids:
            assert person_id in graph[neighbor_id]
        



    

    
    

    
 