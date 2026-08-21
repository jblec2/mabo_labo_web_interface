from django.urls import path
from . import views

app_name = "web_ui"
urlpatterns = [
    path("", views.MapView.as_view(), name="sites_map"),
    path("sites/", views.SiteListView.as_view(), name="site_list"),
    path("sites/<int:site_id>/", views.SiteDetailView.as_view(), name="site_detail"),
    path("sites/<int:site_id>/timeseries.csv", views.SiteTimeSeriesCsvView.as_view(), name="site_timeseries_csv"),
    path("sites/<int:site_id>/chart/", views.ChartView.as_view(), name="timeseries_chart"),
]

