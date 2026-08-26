from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(_("name"), max_length=100, unique=True)

    class Meta:
        verbose_name = _("category")
        verbose_name_plural = _("categories")
        ordering = ["name"]

    def __str__(self):
        return self.name


class StudySites(models.Model):
    site_id = models.BigAutoField(db_column="id", primary_key=True)
    site_name = models.TextField(db_column="site_name", max_length=60, blank=True)
    site_short_name = models.TextField(db_column="site_short_name", max_length=25, blank=True)
    country = models.TextField(db_column="country", max_length=50, blank=True)
    latitude = models.FloatField(db_column="latitude", blank=True, null=True)
    longitude = models.FloatField(db_column="longitude", blank=True, null=True)
    well_name = models.TextField(db_column="well_name", max_length=25, blank=True)

    status = models.CharField(db_column="status", max_length=25)

    class Meta:
        managed = False
        db_table = 'study_sites'
        unique_together = (('site_short_name', 'well_name'),)

    def __str__(self):
        return f"{self.site_short_name} / {self.well_name}"



class TimeSeries(models.Model):
    datetime = models.DateTimeField(db_column="datetime", null=True)

    site_short_name_id = models.TextField(db_column="site_short_name", max_length=25, blank=True, null=False)
    well_name_id= models.TextField(db_column="well_name", max_length=25, blank=True, null=False)

    well = models.ForeignObject(
        StudySites,
        on_delete=models.RESTRICT,
        from_fields= ["site_short_name_id", "well_name_id" ],
        to_fields=['site_short_name', 'well_name'],
        related_name="%(class)s"
    )
    category = models.ForeignKey(
        Category,
        verbose_name=_("category"),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s",
    )
    class Meta:
        abstract = True




class WtdTimeSeriesRaw(TimeSeries):
    pres_kpa = models.DecimalField(db_column="pres_kpa", max_digits=10, decimal_places=5, blank=True, null=True)

    class Meta(TimeSeries.Meta):
        managed = False
        db_table = 'wtd_time_series_raw'
        unique_together = (("site_short_name_id", "well_name_id", "datetime"),)


class WtdTimeSeriesCleaned(TimeSeries):
    pres_kpa = models.DecimalField(db_column="pres_kpa", max_digits=10, decimal_places=5, blank=True, null=True)

    class Meta(TimeSeries.Meta):
        managed = False
        db_table = 'wtd_time_series_cleaned'
        unique_together = (("site_short_name_id", "well_name_id", "datetime"),)


class DischargeTimeSeriesRaw(TimeSeries):
    ultrasonic_depth = models.DecimalField(db_column="ultrasonic_depth", max_digits=10, decimal_places=5, blank=True, null=True)
    pressure_depth = models.DecimalField(db_column="pressure_depth", max_digits=10, decimal_places=5, blank=True, null=True)
    water_velocity = models.DecimalField(db_column="water_velocity", max_digits=10, decimal_places=5, blank=True, null=True)
    rssi = models.DecimalField(db_column="rssi", max_digits=10, decimal_places=5, blank=True, null=True)
    signal_spread = models.DecimalField(db_column="signal_spread", max_digits=10, decimal_places=5, blank=True, null=True)

    class Meta(TimeSeries.Meta):
        managed = False
        db_table = 'discharge_time_series_raw'
        unique_together = (("site_short_name_id", "well_name_id", "datetime"),)


class DischargeTimeSeriesCleaned(TimeSeries):
    discharge_m3_s = models.DecimalField(db_column="discharge_m3_s", max_digits=10, decimal_places=5, blank=True, null=True)
    pressure_depth = models.DecimalField(db_column="pressure_depth", max_digits=10, decimal_places=5, blank=True, null=True)
    water_velocity = models.DecimalField(db_column="water_velocity", max_digits=10, decimal_places=5, blank=True, null=True)
    rssi = models.DecimalField(db_column="rssi", max_digits=10, decimal_places=5, blank=True, null=True)
    signal_spread = models.DecimalField(db_column="signal_spread", max_digits=10, decimal_places=5, blank=True, null=True)

    class Meta(TimeSeries.Meta):
        managed = False
        db_table = 'discharge_time_series_cleaned'
        unique_together = (("site_short_name_id", "well_name_id", "datetime"),)

