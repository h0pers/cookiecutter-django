from django.urls import re_path

from .views import spa_view

app_name = "spa"
urlpatterns = [
    # Vue Router handles every path under /app/, so each one renders the same shell
    re_path(r"^", view=spa_view, name="index"),
]
