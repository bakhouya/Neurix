

import uuid
from django.db import models
from utils.BaseModel import BaseModel



# =============================================================================================
# Visitor Model for tracking visitors 
# =============================================================================================
class Visitor(models.Model):
    DEVICE_TYPES = [('desktop', 'Desktop'),  ('tablet', 'Tablet'), ('mobile', 'Mobile'), ('bot', 'Bot'),]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    session_key = models.CharField(max_length=40, db_index=True)
    ip_address = models.GenericIPAddressField(protocol='both', unpack_ipv4=True)
    user_agent = models.TextField(blank=True)
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPES, default='desktop', verbose_name="Device Type")

    city = models.CharField(max_length=100, null=True, blank=True, verbose_name="City")
    country = models.CharField(max_length=100, null=True, blank=True, verbose_name="Country")
    country_code = models.CharField(max_length=4, null=True, blank=True, verbose_name="Country Code")
    latitude = models.FloatField(null=True, blank=True, verbose_name="Latitude",)
    longitude = models.FloatField(null=True, blank=True, verbose_name="Longitude",)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=['session_key']),
            models.Index(fields=['created_at']),
            models.Index(fields=['country', 'city', 'country_code']),
            models.Index(fields=['latitude', 'longitude']),
        ]

    def __str__(self):
        return str(self.ip_address)
# =============================================================================================
# 
# 
# =============================================================================================
# Visit Model for tracking visits
# regiester one visit for one visitor in 24h
# =============================================================================================
class Visit(BaseModel):
    visitor     = models.ForeignKey(Visitor, on_delete=models.CASCADE, related_name="visits")
    page_url    = models.URLField(max_length=500)
    referrer    = models.URLField(max_length=500, blank=True)
    date        = models.DateField()

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=['visitor', 'date'],
                name='unique_visit_per_day'
            )
        ]
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['page_url']),
        ]

    def __str__(self):
        return f"{self.visitor.id} - {self.created_at}"
# =============================================================================================

