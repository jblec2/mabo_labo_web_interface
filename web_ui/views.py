from .models import StudySites, WtdTimeSeriesRaw
from django.db.models import Exists, OuterRef
from django.views import generic
from django.urls import reverse
from django.views.generic.detail import SingleObjectMixin, BaseDetailView
import csv
from django.utils.dateparse import parse_date
from django.http import HttpResponse
import io, base64

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.dates import MonthLocator
import matplotlib.dates as mdates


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
                "status" : site.status,
                "detail_url" : reverse("web_ui:site_detail", args=[site.site_id]),
                "has_readings" : site.has_readings
            }
            for site in sites
            if site.latitude is not None
            and site.longitude is not None
        ]
        context["amount"] = len(sites)

        return context

    def get_queryset(self):
        has_readings = WtdTimeSeriesRaw.objects.filter(
            site_short_name_id=OuterRef("site_short_name"),
            well_name_id=OuterRef("well_name"),
        )
        return StudySites.objects.annotate(
            has_readings=Exists(has_readings)
        ).order_by("site_name")



class SiteListView(generic.ListView):
    model = StudySites
    template_name="web_ui/site_list.html"
    paginate_by = 25
    context_object_name = "sites"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context



class SiteDetailView(SingleObjectMixin, generic.ListView):
    model = StudySites
    template_name="web_ui/site_detail.html"
    paginate_by = 25
    context_object_name = "site"
    pk_url_kwarg = "site_id"

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=StudySites.objects.all())
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        readings = WtdTimeSeriesRaw.objects.filter(
            site_short_name_id = self.object.site_short_name,
            well_name_id = self.object.well_name,
        ).order_by("datetime")
        context["readings"] = readings
        context["readings_json"] = list(readings.values("datetime", "pres_kpa"))

        paginator = self.get_paginator(self.get_queryset() , per_page=25)
        page_number = context["page_obj"].number
        context["adjusted_elided_pages"] = paginator.get_elided_page_range(page_number)

        return context

    def get_queryset(self):
        return self.object.wtdtimeseriesraw.all().order_by("datetime")



class SiteTimeSeriesCsvView(BaseDetailView):
    model = StudySites
    pk_url_kwarg = "site_id"

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=StudySites.objects.all())
        site = self.object

        readings = WtdTimeSeriesRaw.objects.filter(
            site_short_name_id=site.site_short_name,
            well_name_id=site.well_name,
        ).order_by("datetime")

        start = parse_date(request.GET.get("start", ""))
        end = parse_date(request.GET.get("end", ""))
        if start:
            readings = readings.filter(datetime__date__gte=start)
        if end:
            readings = readings.filter(datetime__date__lte=end)

        filename = f"{site.site_short_name}_{site.well_name}_timeseries.csv"
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{filename}"'

        writer = csv.writer(response)
        writer.writerow(["datetime", "pres_kpa"])
        for dt, pres in readings.values_list("datetime", "pres_kpa"):
            writer.writerow([dt.isoformat() if dt else "", pres])

        return response



class ChartView(generic.DetailView):
    model = StudySites
    template_name="web_ui/timeseries_chart.html"
    pk_url_kwarg = "site_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        readings = WtdTimeSeriesRaw.objects.filter(
            site_short_name_id = self.object.site_short_name,
            well_name_id = self.object.well_name,
        ).order_by("datetime")
        context["readings"] = readings
        context["readings_json"] = list(readings.values("datetime", "pres_kpa"))
        return context

