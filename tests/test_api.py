import app
import pytest
from database.init_db import init_db


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated SQLite database with two sample AED records."""
    database_path = tmp_path / "test_aeds.db"
    init_db(database_path)

    connection = app.sqlite3.connect(database_path)
    try:
        connection.executemany(
            """
            INSERT INTO aeds (name, address, latitude, longitude, notes)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    "Test AED 1",
                    "100 Test Street",
                    35.6001,
                    -82.5501,
                    "Artificial test record 1",
                ),
                (
                    "Test AED 2",
                    "200 Test Avenue",
                    35.6002,
                    -82.5502,
                    "Artificial test record 2",
                ),
            ],
        )
        connection.commit()
    finally:
        connection.close()

    monkeypatch.setattr(app, "DATABASE_PATH", database_path)
    return database_path


def test_get_aeds_returns_200(test_database):
    response = app.app.test_client().get("/api/aeds")

    assert response.status_code == 200


def test_get_aeds_returns_json(test_database):
    response = app.app.test_client().get("/api/aeds")

    assert response.is_json


def test_get_aeds_contains_aeds_list(test_database):
    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    assert "aeds" in data
    assert isinstance(data["aeds"], list)


def test_get_aeds_returns_2_sample_records(test_database):
    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    assert response.status_code == 200
    assert len(data["aeds"]) == 2
    assert {aed["name"] for aed in data["aeds"]} == {
        "Test AED 1",
        "Test AED 2",
    }


def test_aed_records_have_required_fields(test_database):
    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    required_fields = {
        "id",
        "name",
        "address",
        "latitude",
        "longitude",
        "notes",
    }

    assert len(data["aeds"]) == 2

    for aed in data["aeds"]:
        assert required_fields.issubset(aed.keys())


def test_get_aeds_returns_500_when_database_connection_fails(monkeypatch):
    def raise_connection_error():
        raise app.sqlite3.OperationalError("Database connection failed")

    monkeypatch.setattr(app, "get_db_connection", raise_connection_error)

    test_app = app.app.test_client()
    response = test_app.get("/api/aeds")

    assert response.status_code == 500


def test_get_aeds_returns_500_and_closes_connection_on_query_failure(monkeypatch):
    class FakeConnection:
        closed = False

        def execute(self, query):
            raise app.sqlite3.OperationalError("SQL query failed")

        def close(self):
            self.closed = True

    fake_connection = FakeConnection()

    monkeypatch.setattr(
        app,
        "get_db_connection",
        lambda: fake_connection,
    )

    test_app = app.app.test_client()
    response = test_app.get("/api/aeds")

    assert response.status_code == 500
    assert fake_connection.closed is True


def test_home_page_returns_200():
    response = app.app.test_client().get("/")

    assert response.status_code == 200
    assert "text/html" in response.content_type


def test_css_route_returns_200():
    response = app.app.test_client().get("/css/style.css")

    assert response.status_code == 200
    assert "text/css" in response.content_type


def test_javascript_route_returns_200():
    response = app.app.test_client().get("/js/app.js")

    assert response.status_code == 200
    assert "javascript" in response.content_type


def test_get_aeds_returns_empty_list_when_database_is_empty(monkeypatch):
    connection = app.sqlite3.connect(":memory:")
    connection.row_factory = app.sqlite3.Row

    connection.execute(
        """
        CREATE TABLE aeds (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            notes TEXT,
            official_map_number INTEGER,
            building_code TEXT,
            location_description TEXT,
            coordinate_type TEXT,
            verification_status TEXT,
            public_access_status TEXT,
            access_hours TEXT NOT NULL DEFAULT 'Not confirmed',
            access_restrictions TEXT NOT NULL DEFAULT 'Not confirmed',
            operational_status TEXT NOT NULL DEFAULT 'Not confirmed'
        )
        """
    )

    monkeypatch.setattr(
        app,
        "get_db_connection",
        lambda: connection,
    )

    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    assert response.status_code == 200
    assert data == {"aeds": []}
