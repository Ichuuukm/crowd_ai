from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# =========================
# USER PROFILE (ROLE SYSTEM)
# =========================

class UserProfile(models.Model):

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('staff', 'Monitoring Staff'),
        ('authority', 'Emergency Authority'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    phone = models.CharField(max_length=15, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"


# =========================
# CCTV CAMERA MODEL
# =========================

class Camera(models.Model):

    STATUS_CHOICES = (
        ('safe', 'Safe'),
        ('warning', 'Warning'),
        ('alert', 'Crowd Alert'),
    )

    name = models.CharField(max_length=100)

    location = models.CharField(max_length=200)

    video = models.FileField(upload_to='camera_videos/')

    people_count = models.IntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='safe'
    )

    added_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} ({self.location})"


# =========================
# SYSTEM CONFIGURATION
# =========================

class SystemConfig(models.Model):

    crowd_threshold = models.IntegerField(default=20)

    abnormal_movement_detection = models.BooleanField(default=True)

    fire_smoke_detection = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "System Configuration"


# =========================
# INCIDENT DETECTION
# =========================

class Incident(models.Model):

    INCIDENT_TYPES = (
        ('crowd_density', 'Crowd Density'),
        ('abnormal_movement', 'Abnormal Movement'),
        ('collapse', 'Human Collapse'),
        ('fire', 'Fire / Smoke'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('resolved', 'Resolved'),
    )

    camera = models.ForeignKey(Camera, on_delete=models.CASCADE)

    incident_type = models.CharField(
        max_length=50,
        choices=INCIDENT_TYPES
    )

    description = models.TextField(blank=True)

    people_count = models.IntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    detected_time = models.DateTimeField(auto_now_add=True)

    verified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.incident_type} - {self.camera.location}"


# =========================
# ALERT MODEL (FOR AUTHORITY)
# =========================

class Alert(models.Model):

    camera = models.ForeignKey(Camera, on_delete=models.CASCADE)

    people_count = models.IntegerField()

    alert_type = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.camera.name} - {self.alert_type}"


# =========================
# INCIDENT REPORT
# =========================

class IncidentReport(models.Model):

    incident = models.ForeignKey(Incident, on_delete=models.CASCADE)

    report_generated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    report_details = models.TextField()

    report_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report for Incident {self.incident.id}"