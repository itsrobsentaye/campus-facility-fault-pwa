from functools import wraps
import json
from pathlib import Path

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.db.models import Count, Q
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import (
    CategoryForm,
    EmailAuthenticationForm,
    FacilityForm,
    FaultReportForm,
    ManagerReviewForm,
    RegistrationForm,
    StaffProgressForm,
    UserManagementForm,
)
from .models import (
    Facility,
    FaultCategory,
    FaultReport,
    MaintenanceAssignment,
    Notification,
    StatusHistory,
    User,
)
from .services import assign_report, update_report_progress

UserModel = get_user_model()
REPORTER_ROLES = (User.Role.STUDENT, User.Role.TEACHER)


def manifest_view(request):
    manifest_path = Path(__file__).resolve().parent.parent / "static" / "manifest.json"
    with manifest_path.open(encoding="utf-8") as manifest_file:
        return JsonResponse(json.load(manifest_file), content_type="application/manifest+json")


def service_worker_view(request):
    worker_path = Path(__file__).resolve().parent.parent / "static" / "sw.js"
    response = HttpResponse(worker_path.read_text(encoding="utf-8"), content_type="application/javascript")
    response["Service-Worker-Allowed"] = "/"
    response["Cache-Control"] = "no-cache"
    return response


def offline_view(request):
    return render(request, "maintenance/offline.html")


def role_required(*roles):
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapped(request, *args, **kwargs):
            if request.user.role not in roles:
                return HttpResponseForbidden("Your account does not have permission to view this page.")
            return view_func(request, *args, **kwargs)

        return wrapped

    return decorator


def role_home(user):
    if user.role in REPORTER_ROLES:
        return "reporter_dashboard"
    if user.role == User.Role.MAINTENANCE_MANAGER:
        return "manager_dashboard"
    if user.role == User.Role.MAINTENANCE_STAFF:
        return "staff_dashboard"
    if user.role == User.Role.ADMINISTRATOR:
        return "administrator_dashboard"
    return "login"


def login_view(request):
    if request.user.is_authenticated:
        return redirect(role_home(request.user))
    form = EmailAuthenticationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if user is None:
            form.add_error(None, "The email or password was not recognized.")
        elif not user.is_active:
            form.add_error(None, "This account is inactive. Contact an administrator.")
        else:
            login(request, user)
            return redirect(role_home(user))
    return render(request, "maintenance/auth/login.html", {"form": form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect(role_home(request.user))
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account is ready. You can now report and track faults.")
        return redirect("reporter_dashboard")
    return render(request, "maintenance/auth/register.html", {"form": form})


@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    return redirect(role_home(request.user))


@role_required(*REPORTER_ROLES)
def reporter_dashboard(request):
    reports = FaultReport.objects.filter(reporter=request.user)
    context = {
        "total_reports": reports.count(),
        "in_progress_count": reports.filter(status=FaultReport.Status.IN_PROGRESS).count(),
        "resolved_count": reports.filter(status=FaultReport.Status.COMPLETED).count(),
        "recent_reports": reports.select_related("facility", "category")[:6],
    }
    return render(request, "maintenance/reporter/dashboard.html", context)


@role_required(*REPORTER_ROLES)
def report_create(request):
    form = FaultReportForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        report = form.save(commit=False)
        report.reporter = request.user
        report.save()
        messages.success(request, f"Your report was submitted. Reference: {report.reference_id}")
        return redirect("report_detail", pk=report.pk)
    return render(request, "maintenance/reporter/report_form.html", {"form": form})


@role_required(*REPORTER_ROLES)
def my_reports(request):
    reports = FaultReport.objects.filter(reporter=request.user).select_related("facility", "category")
    status = request.GET.get("status", "")
    if status in FaultReport.Status.values:
        reports = reports.filter(status=status)
    return render(
        request,
        "maintenance/reporter/report_list.html",
        {"reports": reports, "selected_status": status, "status_choices": FaultReport.Status.choices},
    )


def scoped_report_for_user(user, pk):
    base = FaultReport.objects.select_related("reporter", "facility", "category")
    if user.role in REPORTER_ROLES:
        return get_object_or_404(base.filter(reporter=user), pk=pk)
    if user.role == User.Role.MAINTENANCE_MANAGER:
        return get_object_or_404(base, pk=pk)
    if user.role == User.Role.MAINTENANCE_STAFF:
        return get_object_or_404(
            base.filter(assignments__assigned_staff=user).exclude(
                assignments__assignment_status=MaintenanceAssignment.AssignmentStatus.CANCELLED
            ).distinct(),
            pk=pk,
        )
    if user.role == User.Role.ADMINISTRATOR:
        return get_object_or_404(base, pk=pk)
    return get_object_or_404(base.none(), pk=pk)


@login_required
def report_detail(request, pk):
    report = scoped_report_for_user(request.user, pk)
    return render(
        request,
        "maintenance/reporter/report_detail.html",
        {
            "report": report,
            "history": report.status_history.select_related("updated_by"),
            "assignments": report.assignments.select_related("assigned_staff", "assigned_by"),
        },
    )


@role_required(User.Role.MAINTENANCE_MANAGER)
def manager_dashboard(request):
    reports = FaultReport.objects.select_related("facility", "category", "reporter")
    status = request.GET.get("status", "")
    category_id = request.GET.get("category", "")
    priority = request.GET.get("priority", "")
    overdue = request.GET.get("overdue", "")
    query = request.GET.get("q", "").strip()
    if status in FaultReport.Status.values:
        reports = reports.filter(status=status)
    if category_id.isdigit():
        reports = reports.filter(category_id=category_id)
    if priority in FaultReport.Priority.values:
        reports = reports.filter(priority=priority)
    if overdue == "1":
        reports = reports.filter(expected_resolution_date__lt=timezone.localdate()).exclude(
            status=FaultReport.Status.COMPLETED
        )
    if query:
        reports = reports.filter(
            Q(reference_id__icontains=query)
            | Q(description__icontains=query)
            | Q(facility__facility_name__icontains=query)
            | Q(facility__location__icontains=query)
        )
    all_reports = FaultReport.objects.all()
    status_counts = {value: all_reports.filter(status=value).count() for value, _ in FaultReport.Status.choices}
    priority_counts = {value: all_reports.filter(priority=value).count() for value, _ in FaultReport.Priority.choices}
    context = {
        "reports": reports,
        "categories": FaultCategory.objects.filter(is_active=True),
        "status_choices": FaultReport.Status.choices,
        "priority_choices": FaultReport.Priority.choices,
        "selected_status": status,
        "selected_category": category_id,
        "selected_priority": priority,
        "overdue_filter": overdue,
        "search_query": query,
        "status_counts": status_counts,
        "priority_counts": priority_counts,
        "status_summary": [
            (label, status_counts[value]) for value, label in FaultReport.Status.choices
        ],
        "priority_summary": [
            (label, priority_counts[value]) for value, label in FaultReport.Priority.choices
        ],
        "today": timezone.localdate(),
        "overdue_count": all_reports.filter(expected_resolution_date__lt=timezone.localdate()).exclude(
            status=FaultReport.Status.COMPLETED
        ).count(),
    }
    return render(request, "maintenance/manager/dashboard.html", context)


@role_required(User.Role.MAINTENANCE_MANAGER)
@transaction.atomic
def manager_review(request, pk):
    report = get_object_or_404(FaultReport.objects.select_related("facility", "category", "reporter"), pk=pk)
    if report.status == FaultReport.Status.COMPLETED:
        messages.error(request, "Completed reports cannot be assigned again.")
        return redirect("manager_dashboard")
    form = ManagerReviewForm(request.POST or None, instance=report)
    if request.method == "POST" and form.is_valid():
        try:
            assign_report(
                report=report,
                manager=request.user,
                staff=form.cleaned_data["assigned_staff"],
                category=form.cleaned_data["category"],
                priority=form.cleaned_data["priority"],
                is_possible_duplicate=form.cleaned_data["is_possible_duplicate"],
                expected_resolution_date=form.cleaned_data["expected_resolution_date"],
            )
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, f"Assignment saved for {report.reference_id}.")
            return redirect("manager_dashboard")
    return render(request, "maintenance/manager/review.html", {"report": report, "form": form})


@role_required(User.Role.MAINTENANCE_STAFF)
def staff_dashboard(request):
    assignments = MaintenanceAssignment.objects.filter(
        assigned_staff=request.user,
        assignment_status__in=[
            MaintenanceAssignment.AssignmentStatus.ASSIGNED,
            MaintenanceAssignment.AssignmentStatus.IN_PROGRESS,
        ],
    ).select_related("fault_report__facility", "fault_report__category", "fault_report__reporter")
    return render(
        request,
        "maintenance/staff/dashboard.html",
        {"assignments": assignments, "open_count": assignments.count()},
    )


@role_required(User.Role.MAINTENANCE_STAFF)
def staff_task_detail(request, pk):
    report = get_object_or_404(
        FaultReport.objects.select_related("facility", "category", "reporter").filter(
            assignments__assigned_staff=request.user,
            assignments__assignment_status__in=[
                MaintenanceAssignment.AssignmentStatus.ASSIGNED,
                MaintenanceAssignment.AssignmentStatus.IN_PROGRESS,
                MaintenanceAssignment.AssignmentStatus.COMPLETED,
            ],
        ).distinct(),
        pk=pk,
    )
    form = StaffProgressForm(request.POST or None, report=report)
    if request.method == "POST" and form.is_valid():
        try:
            update_report_progress(
                report=report,
                staff=request.user,
                new_status=form.cleaned_data["status"],
                remarks=form.cleaned_data["remarks"],
            )
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, f"Task marked as {form.cleaned_data['status']}.")
            return redirect("staff_dashboard")
    return render(
        request,
        "maintenance/staff/task_detail.html",
        {"report": report, "form": form, "history": report.status_history.select_related("updated_by")},
    )


@role_required(User.Role.ADMINISTRATOR)
def administrator_dashboard(request):
    account_form = UserManagementForm(prefix="account")
    category_form = CategoryForm(prefix="category")
    facility_form = FacilityForm(prefix="facility")
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add_account":
            account_form = UserManagementForm(request.POST, prefix="account")
            password = request.POST.get("account_password", "")
            if account_form.is_valid() and password:
                user = account_form.save(commit=False)
                try:
                    validate_password(password, user)
                except ValidationError as exc:
                    account_form.add_error(None, exc)
                else:
                    user.set_password(password)
                    user.save()
                    messages.success(request, f"Account created for {user.email}.")
                    return redirect("administrator_dashboard")
            if not password:
                account_form.add_error(None, "Set an initial password for the new account.")
        elif action == "add_category":
            category_form = CategoryForm(request.POST, prefix="category")
            if category_form.is_valid():
                category_form.save()
                messages.success(request, "Fault category added.")
                return redirect("administrator_dashboard")
        elif action == "add_facility":
            facility_form = FacilityForm(request.POST, prefix="facility")
            if facility_form.is_valid():
                facility_form.save()
                messages.success(request, "Campus facility added.")
                return redirect("administrator_dashboard")
    return render(
        request,
        "maintenance/administrator/dashboard.html",
        {
            "account_form": account_form,
            "category_form": category_form,
            "facility_form": facility_form,
            "accounts": User.objects.order_by("full_name"),
            "categories": FaultCategory.objects.order_by("name"),
            "facilities": Facility.objects.order_by("facility_name"),
            "report_count": FaultReport.objects.count(),
            "active_account_count": User.objects.filter(is_active=True).count(),
        },
    )


@role_required(User.Role.ADMINISTRATOR)
def administrator_user_edit(request, pk):
    user = get_object_or_404(User, pk=pk)
    form = UserManagementForm(request.POST or None, instance=user)
    if request.method == "POST" and form.is_valid():
        if user == request.user and (not form.cleaned_data["is_active"] or not form.cleaned_data["is_staff"]):
            form.add_error(None, "You cannot remove your own active administrator access.")
        else:
            form.save()
            messages.success(request, f"Account updated for {user.email}.")
            return redirect("administrator_dashboard")
    return render(request, "maintenance/administrator/edit_user.html", {"form": form, "account": user})


@role_required(User.Role.ADMINISTRATOR)
@require_POST
def administrator_toggle_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if user == request.user:
        messages.error(request, "You cannot deactivate your own account.")
    else:
        user.is_active = not user.is_active
        user.save(update_fields=["is_active"])
        messages.success(request, f"Account {user.email} is now {'active' if user.is_active else 'inactive'}.")
    return redirect("administrator_dashboard")


@role_required(User.Role.ADMINISTRATOR)
def administrator_category_edit(request, pk):
    category = get_object_or_404(FaultCategory, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Category '{category.name}' updated.")
        return redirect("administrator_dashboard")
    return render(request, "maintenance/administrator/edit_item.html", {"form": form, "heading": "Edit fault category"})


@role_required(User.Role.ADMINISTRATOR)
def administrator_facility_edit(request, pk):
    facility = get_object_or_404(Facility, pk=pk)
    form = FacilityForm(request.POST or None, instance=facility)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Campus facility updated.")
        return redirect("administrator_dashboard")
    return render(request, "maintenance/administrator/edit_item.html", {"form": form, "heading": "Edit campus facility"})


@login_required
def notifications_view(request):
    notifications = request.user.notifications.select_related("fault_report")
    return render(request, "maintenance/notifications.html", {"notifications": notifications})


@login_required
@require_POST
def notification_mark_read(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save(update_fields=["is_read"])
    return redirect(request.POST.get("next") or "notifications")


@login_required
@require_POST
def notifications_mark_all_read(request):
    request.user.notifications.filter(is_read=False).update(is_read=True)
    messages.success(request, "All notifications marked as read.")
    return redirect("notifications")


@login_required
def search(request):
    query = request.GET.get("q", "").strip()
    reports = FaultReport.objects.select_related("facility", "category")
    if request.user.role in REPORTER_ROLES:
        reports = reports.filter(reporter=request.user)
    elif request.user.role == User.Role.MAINTENANCE_STAFF:
        reports = reports.filter(assignments__assigned_staff=request.user).distinct()
    if query:
        reports = reports.filter(
            Q(reference_id__icontains=query)
            | Q(description__icontains=query)
            | Q(facility__facility_name__icontains=query)
            | Q(facility__location__icontains=query)
        )
    else:
        reports = reports.none()
    return render(request, "maintenance/search.html", {"reports": reports, "query": query})
