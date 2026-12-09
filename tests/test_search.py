import pytest
from graph import load_data,people,movies,names,build_graph
from landmarks import select_landmarks,build_landmark_distance
from search import Bfs_Algorithm,A_Star_Algorithm,Greedy_Search_Algorithm

def assert_valid_path(path,source,target):
    current=source

    for movie_id,person_id in path:
        assert movie_id in people[person_id]["movies"]
        assert person_id in movies[movie_id]["stars"]
        current=person_id

    assert current == target
    

@pytest.fixture
def loaded_data():
    load_data()
    return people,movies,names


@pytest.fixture
def landmark_distance(loaded_data):
    graph=build_graph()
    landmarks=select_landmarks(graph,5)
    return build_landmark_distance(graph,landmarks)


@pytest.fixture
def pair(loaded_data):
    return "102","158"


def test_bfs_valid_path(pair):
    source,target=pair

    path=Bfs_Algorithm(source,target)

    assert path is not None
    assert_valid_path(path,source,target)


def test_a_star_matches_bfs_length(pair,landmark_distance):
    source,target=pair

    bfs_path=Bfs_Algorithm(source,target)
    a_star_path=A_Star_Algorithm(source,target,landmark_distance)

    assert len(bfs_path) == len(a_star_path)
    assert_valid_path(a_star_path,source,target)


def test_greedy_valid_path(pair,landmark_distance):
    source,target=pair
    path=Greedy_Search_Algorithm(source,target,landmark_distance)
    assert path is not None
    assert_valid_path(path,source,target)


def test_same_source_target(landmark_distance):
    a_star_path=A_Star_Algorithm("102","102",landmark_distance)
    bfs_path=Bfs_Algorithm("158","158")
    assert a_star_path == [] 
    assert bfs_path == []