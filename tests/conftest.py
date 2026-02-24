import os
import sys
import json
import pytest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

import server  # on importe le module pour pouvoir réassigner server.clubs / server.competitions


@pytest.fixture(autouse=True)
def reset_data():
    """
    Recharge clubs/competitions depuis les JSON AVANT chaque test.
    Empêche qu'un test (purchasePlaces) modifie l'état pour les autres.
    """
    clubs_path = os.path.join(PROJECT_ROOT, "clubs.json")
    competitions_path = os.path.join(PROJECT_ROOT, "competitions.json")

    with open(clubs_path, "r", encoding="utf-8") as f:
        server.clubs = json.load(f)["clubs"]

    with open(competitions_path, "r", encoding="utf-8") as f:
        server.competitions = json.load(f)["competitions"]

    yield


@pytest.fixture()
def client():
    server.app.config.update({"TESTING": True})
    with server.app.test_client() as client:
        yield client
