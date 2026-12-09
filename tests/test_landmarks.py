import pytest
from graph import load_data,people,movies,names,person_id_for_name,neighbors_for_person,build_graph
from landmarks import select_landmarks,calculate_distances,build_landmark_distance


@pytest.fixture

def loaded_data():
    load_data()
    return people,movies,names


def test_select_landmarks(loaded_data):
    people,movies,names=loaded_data
    graph=build_graph()
    landmarks=select_landmarks(graph,5)
    assert len(set(landmarks)) == 5
    for landmark in landmarks:
        assert landmark in people
    assert len(landmarks) == 5


def test_build_landmark_distamce(loaded_data):
    people,movies,names=loaded_data
    graph=build_graph()
    landmarks=select_landmarks(graph,5)
    result=build_landmark_distance(graph,landmarks)
    assert len(set(result.keys())) == len(landmarks)

    for landmark in landmarks:
        assert result[landmark][landmark] == 0
   

def test_calculate_distances(loaded_data):
    people,movies,names=loaded_data
    graph=build_graph()
    landmarks=select_landmarks(graph,5)
    landmark=next(iter(landmarks))
    distances=calculate_distances(graph,landmark)
    assert distances[landmark] == 0

    for neighbor in graph[landmark]:
        if neighbor != landmark:
            assert distances[neighbor] == 1
    for person_id,distance in distances.items():
        for neighbor_id in graph[person_id]:
            assert ((distances[neighbor_id] - distance) <= 1)
  





    