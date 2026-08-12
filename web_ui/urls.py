from django.urls import path
from . import views

app_name = "web_ui"
urlpatterns = [
    path("", views.MapView.as_view(), name="sites_map"),
]

