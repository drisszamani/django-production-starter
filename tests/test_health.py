from unittest.mock import patch

import pytest
from django.db import OperationalError
from django.test import Client


def test_liveness_does_not_access_database(client: Client) -> None:
    response = client.get("/health/live/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.django_db
def test_readiness_with_database(client: Client) -> None:
    response = client.get("/health/ready/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_does_not_expose_database_errors(client: Client) -> None:
    with patch(
        "apps.health.views.connection.cursor",
        side_effect=OperationalError("internal connection details"),
    ):
        response = client.get("/health/ready/")
    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}


def test_health_rejects_unsafe_methods(client: Client) -> None:
    assert client.post("/health/live/").status_code == 405
