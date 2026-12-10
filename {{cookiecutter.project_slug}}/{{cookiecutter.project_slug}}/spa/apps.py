from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class SpaConfig(AppConfig):
    name = "{{ cookiecutter.project_slug }}.spa"
    verbose_name = _("SPA")
