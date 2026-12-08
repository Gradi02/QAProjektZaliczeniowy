import sys

import chess
import pytest
from fastapi.testclient import TestClient


class InMemoryDocument:
    def __init__(self, collection, document_id):
        self.collection = collection
        self.id = document_id

    @property
    def exists(self):
        return self.id in self.collection.documents

    def get(self):
        return self

    def to_dict(self):
        return dict(self.collection.documents[self.id])

    def update(self, updates):
        self.collection.documents[self.id].update(updates)


class InMemoryCollection:
    def __init__(self):
        self.documents = {}
        self.next_id = 1

    def add(self, data):
        document_id = f"test-game-{self.next_id}"
        self.next_id += 1
        self.documents[document_id] = dict(data)
        return None, InMemoryDocument(self, document_id)

    def document(self, document_id):
        return InMemoryDocument(self, document_id)


class InMemoryFirestore:
    def __init__(self):
        self.games = InMemoryCollection()

    def collection(self, name):
        assert name == "games"
        return self.games


@pytest.fixture
def game_api(monkeypatch):
    sys.modules.pop("app.game_service.chess_parser", None)
    from app.game_service import main as game_service

    database = InMemoryFirestore()
    current_user = {"id": "test-user"}
    monkeypatch.setattr(game_service, "db", database)
    game_service.app.dependency_overrides[game_service.get_current_user_id] = (
        lambda: current_user["id"]
    )

    with TestClient(game_service.app) as client:
        yield client, database, current_user

    game_service.app.dependency_overrides.pop(
        game_service.get_current_user_id, None
    )


def create_game(client):
    response = client.post("/newgame", json={"mode": "freeplay"})
    assert response.status_code == 200
    return response.json()["game_id"]


def test_game_api_parses_command_executes_move_and_returns_updated_state(game_api):
    client, database, _ = game_api
    game_id = create_game(client)

    proposal = client.post(
        f"/game/{game_id}/analyze-command",
        json={"command_text": "e cztery"},
    )

    assert proposal.status_code == 200
    assert proposal.json()["proposed_move_uci"] == "e2e4"
    assert database.games.documents[game_id]["history_uci"] == ""

    execution = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": proposal.json()["proposed_move_uci"]},
    )

    assert execution.status_code == 200
    assert execution.json()["current_state"]["history"] == ["e4"]

    state = client.get(f"/game/{game_id}")
    assert state.status_code == 200
    expected_board = chess.Board()
    expected_board.push_uci("e2e4")
    assert state.json()["fen"] == expected_board.fen()
    assert state.json()["history"] == ["e4"]


def test_illegal_command_and_move_do_not_change_game_state(game_api):
    client, database, _ = game_api
    game_id = create_game(client)
    initial_fen = database.games.documents[game_id]["fen"]

    analysis = client.post(
        f"/game/{game_id}/analyze-command",
        json={"command_text": "wieża a cztery"},
    )
    assert analysis.status_code == 200
    assert analysis.json()["success"] is False

    execution = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": "g1e5"},
    )
    assert execution.status_code == 400
    assert database.games.documents[game_id]["fen"] == initial_fen
    assert database.games.documents[game_id]["history_uci"] == ""


def test_game_endpoints_reject_a_different_user(game_api):
    client, database, current_user = game_api
    game_id = create_game(client)
    current_user["id"] = "another-user"

    response = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": "e2e4"},
    )

    assert response.status_code == 403
    assert database.games.documents[game_id]["history_uci"] == ""
