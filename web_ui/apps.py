from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

class WebUiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "web_ui"
    verbose_name = _("web_ui")
