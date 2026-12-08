import random
import sys

import chess
import pytest
from fastapi.testclient import TestClient


def build_legal_move_cases(count=50):
    rng = random.Random(20261208)
    board = chess.Board()
    cases = []

    while len(cases) < count:
        if board.is_game_over():
            board = chess.Board()

        legal_moves = list(board.legal_moves)
        history = tuple(move.uci() for move in board.move_stack)
        cases.append((history, rng.choice(legal_moves).uci()))
        board.push(rng.choice(legal_moves))

    return cases


def build_illegal_move_cases(legal_move_cases):
    cases = []
    for history, _ in legal_move_cases:
        board = chess.Board()
        for move_uci in history:
            board.push_uci(move_uci)

        from_square = next(
            square
            for square in chess.SQUARES
            if board.piece_at(square)
            and board.piece_at(square).color == board.turn
        )
        illegal_move = next(
            chess.Move(from_square, to_square)
            for to_square in chess.SQUARES
            if to_square != from_square
            and chess.Move(from_square, to_square) not in board.legal_moves
        )
        cases.append((history, illegal_move.uci()))

    return cases


LEGAL_MOVE_CASES = build_legal_move_cases()
ILLEGAL_MOVE_CASES = build_illegal_move_cases(LEGAL_MOVE_CASES)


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


def set_game_history(database, game_id, history):
    board = chess.Board()
    for move_uci in history:
        board.push_uci(move_uci)

    document = database.games.documents[game_id]
    document["history_uci"] = " ".join(history)
    document["fen"] = board.fen()
    return board


def test_game_api_parses_command_executes_move_and_returns_updated_state(game_api):
    client, database, _ = game_api
    game_id = create_game(client)
    initial_fen = database.games.documents[game_id]["fen"]

    proposal = client.post(
        f"/game/{game_id}/analyze-command",
        json={"command_text": "e cztery"},
    )

    assert proposal.status_code == 200
    assert proposal.json()["proposed_move_uci"] == "e2e4"
    assert database.games.documents[game_id]["history_uci"] == ""
    assert database.games.documents[game_id]["fen"] == initial_fen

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


@pytest.mark.parametrize(
    ("history", "move_uci"),
    LEGAL_MOVE_CASES,
    ids=[f"legal-{index:02d}" for index in range(1, len(LEGAL_MOVE_CASES) + 1)],
)
def test_api_accepts_legal_moves_and_updates_state(
    game_api, history, move_uci, record_property
):
    client, database, _ = game_api
    game_id = create_game(client)
    board = set_game_history(database, game_id, history)
    initial_fen = board.fen()
    initial_history = " ".join(history)
    move = chess.Move.from_uci(move_uci)
    assert move in board.legal_moves

    expected_board = board.copy()
    expected_san = board.san(move)
    expected_board.push(move)
    record_property("history_uci_before", initial_history)
    record_property("fen_before", initial_fen)
    record_property("move_uci", move_uci)

    response = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": move_uci},
    )
    record_property("http_status", response.status_code)
    record_property("response_json", response.text)
    assert response.status_code == 200

    data = database.games.documents[game_id]
    record_property("fen_after", data["fen"])
    record_property("history_uci_after", data["history_uci"])
    assert data["fen"] == expected_board.fen()
    assert data["history_uci"] == " ".join((*history, move_uci))
    assert response.json()["current_state"]["history"][-1] == expected_san


@pytest.mark.parametrize(
    ("history", "move_uci"),
    ILLEGAL_MOVE_CASES,
    ids=[f"illegal-{index:02d}" for index in range(1, len(ILLEGAL_MOVE_CASES) + 1)],
)
def test_api_rejects_illegal_moves_without_changing_state(
    game_api, history, move_uci, record_property
):
    client, database, _ = game_api
    game_id = create_game(client)
    board = set_game_history(database, game_id, history)
    initial_fen = board.fen()
    initial_history = " ".join(history)
    assert chess.Move.from_uci(move_uci) not in board.legal_moves
    record_property("history_uci_before", initial_history)
    record_property("fen_before", initial_fen)
    record_property("move_uci", move_uci)

    response = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": move_uci},
    )
    record_property("http_status", response.status_code)
    record_property("response_json", response.text)
    assert response.status_code == 400

    data = database.games.documents[game_id]
    record_property("fen_after", data["fen"])
    record_property("history_uci_after", data["history_uci"])
    assert data["fen"] == initial_fen
    assert data["history_uci"] == initial_history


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


def test_surrender_ends_game_and_rejects_later_moves(game_api):
    client, database, _ = game_api
    game_id = create_game(client)

    move_response = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": "e2e4"},
    )
    assert move_response.status_code == 200
    game = database.games.documents[game_id]
    fen_before_surrender = game["fen"]
    history_before_surrender = game["history_uci"]

    surrender_response = client.post(f"/game/{game_id}/surrender")

    assert surrender_response.status_code == 200
    assert surrender_response.json()["current_state"]["is_game_over"] is True
    assert game["is_game_over"] is True
    assert game["result"] == "Partia Poddana: 1-0"
    assert game["fen"] == fen_before_surrender
    assert game["history_uci"] == history_before_surrender

    later_move_response = client.post(
        f"/game/{game_id}/execute-move",
        json={"move_uci": "e7e5"},
    )

    assert later_move_response.status_code == 400
    assert game["fen"] == fen_before_surrender
    assert game["history_uci"] == history_before_surrender
