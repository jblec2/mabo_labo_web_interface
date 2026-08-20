from django.shortcuts import render
from .models import StudySites, TimeSeries
from django.views import generic


class MapView(generic.ListView):
    model = StudySites
    template_name="web_ui/map.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        sites = context["object_list"]
        context["sites_json"] = [
            {
                "site_name": site.site_name,
                "site_short_name": site.site_short_name,
                "latitude": site.latitude,
                "longitude": site.longitude,
                "well_name": site.well_name,
                "id": site.site_id,
                "status" : site.status

            }
            for site in sites
            if site.latitude is not None
            and site.longitude is not None
        ]
        context["amount"] = len(sites)
        return context


class SiteListView(generic.ListView):
    model = StudySites
    template_name="web_ui/site_list.html"
    paginate_by = 25
    context_object_name = "sites"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(f"\nObject list : {context['object_list']}\n")
        return context


class SiteDetailView(generic.DetailView):
    model = StudySites
    template_name="web_ui/site_detail.html"
    paginate_by = 25
    context_object_name = "site"
    pk_url_kwarg = "site_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        readings = TimeSeries.objects.filter(
            site_short_name_id = self.object.site_short_name,
            well_name_id = self.object.well_name,
        ).order_by("datetime")
        context["readings"] = readings
        context["readings_json"] = list(readings.values("datetime", "pres_kpa"))
        return context


class ChartView(generic.DetailView):
    model = StudySites
    template_name="web_ui/timeseries_chart.html"
    pk_url_kwarg = "site_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        readings = TimeSeries.objects.filter(
            site_short_name_id = self.object.site_short_name,
            well_name_id = self.object.well_name,
        ).order_by("datetime")
        context["readings"] = readings
        context["readings_json"] = list(readings.values("datetime", "pres_kpa"))
        return context



class TableView(generic.DetailView):
    model = StudySites
    template_name="web_ui/timeseries_table.html"
    pk_url_kwarg = "site_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        readings = TimeSeries.objects.filter(
            site_short_name_id = self.object.site_short_name,
            well_name_id = self.object.well_name,
        ).order_by("datetime")
        return context
