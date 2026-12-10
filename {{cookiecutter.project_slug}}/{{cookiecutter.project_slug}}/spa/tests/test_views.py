from __future__ import annotations

from http import HTTPStatus
from typing import TYPE_CHECKING

import pytest
from django.urls import reverse

if TYPE_CHECKING:
    from django.test import Client

    from {{ cookiecutter.project_slug }}.users.models import User

pytestmark = pytest.mark.django_db


def test_spa_shell_serves_every_app_url(client: Client):
    response = client.get("/app/some/vue/route/")

    assert response.status_code == HTTPStatus.OK
    assert b'<div id="app"></div>' in response.content
    # Tests run django-vite in dev mode, so the entry point is linked by its source path
    assert b"src/main.ts" in response.content


def test_spa_config_anonymous(client: Client):
    response = client.get("/app/pricing")

    assert response.context["app_config"] == {
        "user": {"is_authenticated": False, "username": None},
        "urls": {
            "login": reverse("account_login"),
            "logout": reverse("account_logout"),
            "signup": reverse("account_signup"),
            "profile": reverse("users:redirect"),
        },
    }
    assert b'<script id="app-config" type="application/json">' in response.content


def test_spa_config_signup_closed(client: Client, settings):
    settings.ACCOUNT_ALLOW_REGISTRATION = False

    response = client.get("/app/")

    assert response.context["app_config"]["urls"]["signup"] is None


def test_spa_config_authenticated(client: Client, user: User):
    client.force_login(user)

    response = client.get("/app/")

    assert response.context["app_config"]["user"] == {
        "is_authenticated": True,
        "username": user.get_username(),
    }
