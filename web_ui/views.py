from django.shortcuts import render
from .models import StudySites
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