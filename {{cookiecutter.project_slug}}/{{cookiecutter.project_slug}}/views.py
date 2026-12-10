from typing import Any

from allauth.account.adapter import get_adapter
from django.urls import reverse
from django.views.generic import TemplateView


class SpaView(TemplateView):
    """Serve the Vue app shell for every URL under /app/.

    The page embeds ``app_config`` with ``json_script``, so the app starts with the
    current user and account URLs without an API request. Keep its shape in sync
    with the ``AppConfig`` type in the frontend.
    """

    template_name = "spa.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        user = self.request.user
        signup_open = get_adapter(self.request).is_open_for_signup(self.request)
        context["app_config"] = {
            "user": {
                "is_authenticated": user.is_authenticated,
                "username": user.get_username() if user.is_authenticated else None,
            },
            "urls": {
                "login": reverse("account_login"),
                "logout": reverse("account_logout"),
                "signup": reverse("account_signup") if signup_open else None,
                "profile": reverse("users:redirect"),
            },
        }
        return context


spa_view = SpaView.as_view()
