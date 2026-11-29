import app


def test_get_aeds_returns_200():
    response = app.app.test_client().get("/api/aeds")

    assert response.status_code == 200


def test_get_aeds_returns_json():
    response = app.app.test_client().get("/api/aeds")

    assert response.is_json


def test_get_aeds_contains_aeds_list():
    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    assert "aeds" in data
    assert isinstance(data["aeds"], list)


def test_get_aeds_returns_17_records():
    response = app.app.test_client().get("/api/aeds")
    data = response.get_json()

    assert len(data["aeds"]) == 17


def test_aed_records_have_required_fields():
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

    for aed in data["aeds"]:
        assert required_fields.issubset(aed.keys())
