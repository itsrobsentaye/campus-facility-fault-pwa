from django.core.exceptions import ValidationError
from django.db import transaction

from .models import (
    FaultReport,
    MaintenanceAssignment,
    Notification,
    StatusHistory,
    User,
)


@transaction.atomic
def assign_report(*, report, manager, staff, category, priority, is_possible_duplicate, expected_resolution_date):
    if staff.role != User.Role.MAINTENANCE_STAFF or not staff.is_active:
        raise ValidationError("Choose an active Maintenance Staff account.")
    if report.status == FaultReport.Status.COMPLETED:
        raise ValidationError("A completed report cannot be assigned again.")

    previous_status = report.status
    report.category = category
    report.priority = priority
    report.is_possible_duplicate = is_possible_duplicate
    report.expected_resolution_date = expected_resolution_date
    if previous_status == FaultReport.Status.SUBMITTED:
        report.status = FaultReport.Status.ASSIGNED
    report.save()

    report.assignments.filter(
        assignment_status__in=[
            MaintenanceAssignment.AssignmentStatus.ASSIGNED,
            MaintenanceAssignment.AssignmentStatus.IN_PROGRESS,
        ]
    ).update(assignment_status=MaintenanceAssignment.AssignmentStatus.CANCELLED)

    assignment_status = (
        MaintenanceAssignment.AssignmentStatus.IN_PROGRESS
        if report.status == FaultReport.Status.IN_PROGRESS
        else MaintenanceAssignment.AssignmentStatus.ASSIGNED
    )
    assignment = MaintenanceAssignment(
        fault_report=report,
        assigned_staff=staff,
        assigned_by=manager,
        assignment_status=assignment_status,
    )
    assignment.full_clean()
    assignment.save()

    history = StatusHistory(
        fault_report=report,
        updated_by=manager,
        previous_status=previous_status,
        new_status=report.status,
        remarks=f"Assigned to {staff.full_name}.",
    )
    history.full_clean()
    history.save()

    Notification.objects.bulk_create(
        [
            Notification(
                user=staff,
                fault_report=report,
                message=f"{report.reference_id} has been assigned to you.",
            ),
            Notification(
                user=report.reporter,
                fault_report=report,
                message=f"{report.reference_id} was assigned to {staff.full_name}.",
            ),
        ]
    )
    return assignment


@transaction.atomic
def update_report_progress(*, report, staff, new_status, remarks):
    allowed = {
        FaultReport.Status.ASSIGNED: {FaultReport.Status.IN_PROGRESS},
        FaultReport.Status.IN_PROGRESS: {
            FaultReport.Status.IN_PROGRESS,
            FaultReport.Status.COMPLETED,
        },
    }
    if new_status not in allowed.get(report.status, set()):
        raise ValidationError("That status change is not allowed.")
    if new_status == FaultReport.Status.COMPLETED and not remarks.strip():
        raise ValidationError("Add a repair description before completing this task.")

    previous_status = report.status
    report.status = new_status
    report.save()

    history = StatusHistory(
        fault_report=report,
        updated_by=staff,
        previous_status=previous_status,
        new_status=new_status,
        remarks=remarks,
    )
    history.full_clean()
    history.save()

    active_assignments = report.assignments.filter(
        assigned_staff=staff,
        assignment_status__in=[
            MaintenanceAssignment.AssignmentStatus.ASSIGNED,
            MaintenanceAssignment.AssignmentStatus.IN_PROGRESS,
        ],
    )
    if new_status == FaultReport.Status.IN_PROGRESS:
        active_assignments.update(assignment_status=MaintenanceAssignment.AssignmentStatus.IN_PROGRESS)
        message = f"Work has started on {report.reference_id}."
    else:
        active_assignments.update(assignment_status=MaintenanceAssignment.AssignmentStatus.COMPLETED)
        message = f"{report.reference_id} has been completed."

    Notification.objects.create(user=report.reporter, fault_report=report, message=message)
    Notification.objects.bulk_create(
        [
            Notification(user=manager, fault_report=report, message=message)
            for manager in User.objects.filter(role=User.Role.MAINTENANCE_MANAGER, is_active=True)
        ]
    )
