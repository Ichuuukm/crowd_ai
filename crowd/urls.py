from django.urls import path
from . import views

urlpatterns = [

    # =========================
    # HOME / AUTHENTICATION
    # =========================

    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),


    # =========================
    # ADMIN PANEL MODULE
    # =========================

    path('adminpanel/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # USER MANAGEMENT
    path('adminpanel/users/', views.manage_users, name='manage_users'),
    path('adminpanel/add-user/', views.add_user, name='add_user'),
    path('adminpanel/update-user/<int:id>/', views.update_user, name='update_user'),
    path('adminpanel/delete-user/<int:id>/', views.delete_user, name='delete_user'),

    # CAMERA MANAGEMENT
    path('adminpanel/cameras/', views.camera_list, name='camera_list'),
    path('adminpanel/cameras/add/', views.add_camera, name='add_camera'),
    path('adminpanel/cameras/delete/<int:id>/', views.delete_camera, name='delete_camera'),

    # SYSTEM CONFIGURATION
    path('adminpanel/system-config/', views.system_config, name='system_config'),

    # INCIDENT MANAGEMENT
    path('adminpanel/incidents/', views.incident_list, name='incident_list'),
    path('adminpanel/incidents/verify/<int:id>/', views.verify_incident, name='verify_incident'),

    # REPORT
    path('adminpanel/report/<int:id>/', views.generate_report, name='generate_report'),
path('adminpanel/cameras/delete/<int:id>/', views.delete_camera, name='delete_camera'),
path('authority/resolve/<int:id>/', views.resolve_alert, name='resolve_alert'),
    # =========================
    # MONITORING STAFF MODULE
    # =========================

    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),

    path('staff/cameras/', views.view_cameras, name='view_cameras'),

    path('staff/alerts/', views.alert_list, name='alert_list'),

    path('staff/report-incident/', views.report_incident, name='report_incident'),


    # =========================
    # EMERGENCY AUTHORITY MODULE
    # =========================

    path('authority/dashboard/', views.authority_dashboard, name='authority_dashboard'),

    path('authority/alerts/', views.authority_alerts, name='authority_alerts'),

    path('authority/incident/<int:id>/', views.incident_detail, name='incident_detail'),

    path('authority/resolve/<int:id>/', views.resolve_incident, name='resolve_incident'),

]