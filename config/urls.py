from django.urls import path

from apps.accounts.views import current_user
from apps.health.views import live, ready

urlpatterns = [
    path("health/live/", live, name="health-live"),
    path("health/ready/", ready, name="health-ready"),
    path("api/v1/me/", current_user, name="current-user"),
]
