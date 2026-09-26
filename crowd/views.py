from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from .models import (
    UserProfile,
    Camera,
    SystemConfig,
    Incident,
    Alert,
    IncidentReport
)


# HOME PAGE
def home(request):
    return render(request, "home.html")


# LOGIN
def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(username=username,password=password)

        if user is not None:

            login(request,user)

            # FIX HERE
            profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={"role":"admin"}
            )

            if profile.role == "admin":
                return redirect("admin_dashboard")

            elif profile.role == "staff":
                return redirect("staff_dashboard")

            else:
                return redirect("authority_dashboard")

    return render(request,"login.html")
# LOGOUT
def user_logout(request):
    logout(request)
    return redirect("home")


# ===============================
# ADMIN MODULE
# ===============================

@login_required
def admin_dashboard(request):

    cameras = Camera.objects.count()
    incidents_qs = Incident.objects.all().order_by("-detected_time")
    alerts = Alert.objects.count()
    people_count = sum(c.people_count for c in Camera.objects.all())

    context = {
        "camera_count": cameras,
        "incident_count": incidents_qs.count(),
        "alert_count": alerts,
        "people_count": people_count,
        "incidents": incidents_qs[:5],
    }

    return render(request, "admin/dashboard.html", context)


# USER MANAGEMENT

@login_required
def manage_users(request):

    users = UserProfile.objects.exclude(role="admin")

    return render(request, "admin/manage_users.html", {"users": users})


@login_required
def add_user(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]
        role = request.POST["role"]
        phone = request.POST["phone"]

        user = User.objects.create_user(
            username=username,
            password=password
        )

        UserProfile.objects.create(
            user=user,
            role=role,
            phone=phone
        )

        messages.success(request, "User created successfully")

        return redirect("manage_users")

    return render(request, "admin/add_user.html")


@login_required
def update_user(request, id):

    profile = get_object_or_404(UserProfile, id=id)

    if request.method == "POST":

        profile.phone = request.POST["phone"]
        profile.role = request.POST["role"]
        profile.save()

        messages.success(request, "User updated")

        return redirect("manage_users")

    return render(request, "admin/update_user.html", {"profile": profile})


@login_required
def delete_user(request, id):

    profile = UserProfile.objects.get(id=id)
    profile.user.delete()

    return redirect("manage_users")


# ===============================
# CAMERA MANAGEMENT
# ===============================

@login_required
def camera_list(request):

    cameras = Camera.objects.all()

    return render(request, "admin/camera_list.html", {"cameras": cameras})


@login_required
def add_camera(request):

    if request.method == "POST":

        name = request.POST["name"]
        location = request.POST["location"]
        video = request.FILES.get("video")

        cam = Camera.objects.create(
            name=name,
            location=location,
            video=video,
            status="Safe",
            added_by=request.user
        )

        if cam.video:
            try:
                count = detect_people(cam.video.path)
                cam.people_count = count
                if count > 25:
                    cam.status = "Crowd Alert"
                elif count > 15:
                    cam.status = "Warning"
                else:
                    cam.status = "Safe"
                cam.save()
            except Exception:
                pass

        messages.success(request, "Camera added successfully")
        return redirect("/adminpanel/cameras/")

    return render(request, "admin/add_camera.html")


@login_required
def delete_camera(request, id):

    camera = get_object_or_404(Camera, id=id)
    camera.delete()
    messages.success(request, "Camera deleted successfully")

    return redirect("camera_list")



# ===============================
# SYSTEM CONFIGURATION
# ===============================

@login_required
def system_config(request):

    config = SystemConfig.objects.first()

    if request.method == "POST":

        threshold = request.POST["threshold"]
        abnormal = request.POST.get("abnormal")
        fire = request.POST.get("fire")

        if not config:
            config = SystemConfig()

        config.crowd_threshold = threshold
        config.abnormal_movement_detection = True if abnormal else False
        config.fire_smoke_detection = True if fire else False

        config.save()

        messages.success(request, "System configuration updated")

        return redirect("system_config")

    return render(request, "admin/system_config.html", {"config": config})


# ===============================
# INCIDENT MANAGEMENT
# ===============================

@login_required
def incident_list(request):

    incidents = Incident.objects.all().order_by("-detected_time")

    return render(request, "admin/incidents.html", {"incidents": incidents})


@login_required
def verify_incident(request, id):

    incident = Incident.objects.get(id=id)

    incident.status = "verified"
    incident.verified_by = request.user
    incident.save()

    messages.success(request, "Incident verified")

    return redirect("incident_list")


# REPORT GENERATION

@login_required
def generate_report(request, id):

    incident = Incident.objects.get(id=id)

    IncidentReport.objects.create(
        incident=incident,
        report_generated_by=request.user,
        report_details=f"Incident report for {incident.incident_type}"
    )

    messages.success(request, "Report generated")

    return redirect("incident_list")


# ===============================
# MONITORING STAFF MODULE
# ===============================

@login_required
def staff_dashboard(request):

    cameras = Camera.objects.all()

    for cam in cameras:

        if cam.people_count > 25:

            # Check if alert already exists
            exists = Alert.objects.filter(
                camera=cam,
                status="Pending"
            ).exists()

            if not exists:

                Alert.objects.create(
                    camera=cam,
                    people_count=cam.people_count,
                    alert_type="Crowd Density High"
                )

    alerts = Alert.objects.all().order_by("-created_at")

    context = {
        "cameras": cameras,
        "alerts": alerts
    }

    return render(request, "staff/dashboard.html", context)

from .ai_detector import detect_people

@login_required
def view_cameras(request):

    cameras = Camera.objects.all()
    rescan = request.GET.get('rescan') == 'true'

    for cam in cameras:
        if cam.video and (cam.people_count == 0 or rescan):
            try:
                count = detect_people(cam.video.path)
                cam.people_count = count

                if count > 25:
                    cam.status = "Crowd Alert"
                elif count > 15:
                    cam.status = "Warning"
                else:
                    cam.status = "Safe"

                cam.save()
            except Exception:
                pass

    return render(request, "staff/cameras.html", {
        "cameras": cameras
    })

@login_required
def alert_list(request):

    alerts = Alert.objects.all().order_by("-created_at")

    context = {
        "alerts": alerts
    }

    return render(request, "staff/alerts.html", context)


@login_required
def report_incident(request):

    cameras = Camera.objects.all()

    if request.method == "POST":

        camera_id = request.POST["camera"]
        incident_type = request.POST["incident_type"]
        description = request.POST["description"]

        camera = Camera.objects.get(id=camera_id)

        Incident.objects.create(
            camera=camera,
            incident_type=incident_type,
            description=description
        )

        messages.success(request, "Incident recorded")

        return redirect("staff_dashboard")

    return render(request, "staff/report_incident.html", {"cameras": cameras})


# ===============================
# EMERGENCY AUTHORITY MODULE
# ===============================

@login_required
def authority_dashboard(request):

    alerts = Alert.objects.all().order_by("-created_at")

    context = {
        "alerts": alerts
    }

    return render(request, "authority/dashboard.html", context)


@login_required
def authority_alerts(request):

    alerts = Alert.objects.all()

    return render(request, "authority/alerts.html", {"alerts": alerts})


@login_required
def incident_detail(request, id):

    incident = Incident.objects.get(id=id)

    return render(request, "authority/incident_detail.html", {"incident": incident})


@login_required
def resolve_incident(request, id):

    incident = get_object_or_404(Incident, id=id)

    incident.status = "resolved"
    incident.save()

    messages.success(request, "Incident resolved")

    return redirect("authority_dashboard")


@login_required
def resolve_alert(request, id):

    alert = get_object_or_404(Alert, id=id)

    alert.status = "Resolved"
    alert.save()

    messages.success(request, "Alert marked as resolved")

    return redirect("/authority/alerts/")