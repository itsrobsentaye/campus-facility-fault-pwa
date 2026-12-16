from django.urls import path

from . import views

urlpatterns = [
    path("manifest.json", views.manifest_view, name="manifest"),
    path("sw.js", views.service_worker_view, name="service_worker"),
    path("offline/", views.offline_view, name="offline"),
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("search/", views.search, name="search"),
    path("notifications/", views.notifications_view, name="notifications"),
    path("notifications/<int:pk>/read/", views.notification_mark_read, name="notification_mark_read"),
    path("notifications/read-all/", views.notifications_mark_all_read, name="notifications_mark_all_read"),
    path("dashboard/reporter/", views.reporter_dashboard, name="reporter_dashboard"),
    path("reports/new/", views.report_create, name="report_create"),
    path("reports/mine/", views.my_reports, name="my_reports"),
    path("reports/<int:pk>/", views.report_detail, name="report_detail"),
    path("manager/", views.manager_dashboard, name="manager_dashboard"),
    path("manager/reports/<int:pk>/review/", views.manager_review, name="manager_review"),
    path("staff/", views.staff_dashboard, name="staff_dashboard"),
    path("staff/tasks/<int:pk>/", views.staff_task_detail, name="staff_task_detail"),
    path("administrator/", views.administrator_dashboard, name="administrator_dashboard"),
    path("administrator/users/<int:pk>/edit/", views.administrator_user_edit, name="administrator_user_edit"),
    path("administrator/users/<int:pk>/toggle/", views.administrator_toggle_user, name="administrator_toggle_user"),
    path("administrator/categories/<int:pk>/edit/", views.administrator_category_edit, name="administrator_category_edit"),
    path("administrator/facilities/<int:pk>/edit/", views.administrator_facility_edit, name="administrator_facility_edit"),
]
