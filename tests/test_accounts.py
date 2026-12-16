import pytest
from django.test import Client

from apps.accounts.models import User


def test_anonymous_request_is_denied(client: Client) -> None:
    assert client.get("/api/v1/me/").status_code == 403


@pytest.mark.django_db
def test_authenticated_user_can_read_own_identity(client: Client) -> None:
    user = User.objects.create_user(username="example", password="local-test-password")
    client.force_login(user)

    response = client.get("/api/v1/me/")

    assert response.status_code == 200
    assert response.json() == {"id": user.pk, "username": "example"}
