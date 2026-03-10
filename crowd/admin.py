from django.contrib import admin
from .models import (
    UserProfile,
    Camera,
    SystemConfig,
    Incident,
    Alert,
    IncidentReport
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "phone", "created_at")
    search_fields = ("user__username", "phone")


@admin.register(Camera)
class CameraAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "status", "added_by", "created_at")
    list_filter = ("status",)
    search_fields = ("name", "location")


@admin.register(SystemConfig)
class SystemConfigAdmin(admin.ModelAdmin):
    list_display = (
        "crowd_threshold",
        "abnormal_movement_detection",
        "fire_smoke_detection",
        "updated_at"
    )


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = (
        "incident_type",
        "camera",
        "people_count",
        "status",
        "detected_time"
    )

    list_filter = ("incident_type", "status")


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):

    list_display = (
        'camera',
        'people_count',
        'alert_type',
        'status',
        'created_at'
    )

@admin.register(IncidentReport)
class IncidentReportAdmin(admin.ModelAdmin):
    list_display = (
        "incident",
        "report_generated_by",
        "report_date"
    )