from django.db import models
from django_enum import EnumField
from django.utils.translation import gettext_lazy as _


class StudySites(models.Model):
    site_name = models.CharField(db_column="site_name", max_length=60, blank=True, null=False)
    site_short_name = models.CharField(db_column="site_short_name", max_length=25, blank=True, null=False)
    country = models.CharField(db_column="country", max_length=50, blank=True, null=False)
    latitude = models.FloatField(db_column="latitude", blank=True, null=True)
    longitude = models.FloatField(db_column="longitude", blank=True, null=True)
    well_name = models.CharField(db_column="well_name", max_length=25, blank=True, null=False)
    site_id = models.BigIntegerField(db_column="id", null=False, primary_key=True)



    status = models.CharField(db_column="status")

    class Meta:
        managed = False
        db_table = 'study_sites'
        unique_together = (('site_name', 'site_short_name', 'well_name'),)
