from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import (
    Facility,
    FaultCategory,
    FaultReport,
    MaintenanceAssignment,
    Notification,
    StatusHistory,
    User,
)


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    ordering = ("email",)
    list_display = ("email", "full_name", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("email", "full_name")
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal information", {"fields": ("full_name", "first_name", "last_name")}),
        ("Role and permissions", {"fields": ("role", "is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email", "full_name", "role", "password1", "password2")}),
    )


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ("facility_name", "facility_type", "location")
    list_filter = ("facility_type",)
    search_fields = ("facility_name", "location")


@admin.register(FaultCategory)
class FaultCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "description")


class MaintenanceAssignmentInline(admin.TabularInline):
    model = MaintenanceAssignment
    extra = 0


class StatusHistoryInline(admin.TabularInline):
    model = StatusHistory
    extra = 0
    readonly_fields = ("updated_at",)


@admin.register(FaultReport)
class FaultReportAdmin(admin.ModelAdmin):
    list_display = ("reference_id", "facility", "category", "priority", "status", "created_at")
    list_filter = ("status", "priority", "category", "created_at")
    search_fields = ("reference_id", "description", "facility__facility_name", "reporter__email")
    readonly_fields = ("reference_id", "created_at", "updated_at")
    inlines = (MaintenanceAssignmentInline, StatusHistoryInline)


@admin.register(MaintenanceAssignment)
class MaintenanceAssignmentAdmin(admin.ModelAdmin):
    list_display = ("fault_report", "assigned_staff", "assigned_by", "assigned_date", "assignment_status")
    list_filter = ("assignment_status", "assigned_date")
    search_fields = ("fault_report__reference_id", "assigned_staff__email", "assigned_by__email")


@admin.register(StatusHistory)
class StatusHistoryAdmin(admin.ModelAdmin):
    list_display = ("fault_report", "previous_status", "new_status", "updated_by", "updated_at")
    list_filter = ("new_status", "updated_at")


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "fault_report", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("user__email", "fault_report__reference_id", "message")
