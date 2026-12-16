from PIL import Image, UnidentifiedImageError
from django.conf import settings
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models, transaction
from django.utils import timezone


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "Student", "Student"
        TEACHER = "Teacher", "Teacher"
        MAINTENANCE_STAFF = "Maintenance Staff", "Maintenance Staff"
        MAINTENANCE_MANAGER = "Maintenance Manager", "Maintenance Manager"
        ADMINISTRATOR = "Administrator", "Administrator"

    username = None
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150)
    role = models.CharField(max_length=30, choices=Role.choices)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name", "role"]
    objects = UserManager()

    def __str__(self):
        return f"{self.full_name} ({self.email})"


class Facility(models.Model):
    class FacilityType(models.TextChoices):
        CLASSROOM = "Classroom", "Classroom"
        DORMITORY = "Dormitory", "Dormitory"
        LABORATORY = "Laboratory", "Laboratory"
        SANITATION = "Sanitation", "Sanitation"
        OFFICE = "Office", "Office"
        OTHER = "Other", "Other"

    facility_name = models.CharField(max_length=150)
    facility_type = models.CharField(max_length=30, choices=FacilityType.choices)
    location = models.CharField(max_length=200)

    class Meta:
        ordering = ["facility_name", "location"]
        constraints = [
            models.UniqueConstraint(
                fields=["facility_name", "location"], name="unique_facility_location"
            )
        ]

    def __str__(self):
        return f"{self.facility_name} — {self.location}"


class FaultCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "fault categories"

    def __str__(self):
        return self.name


def validate_fault_image(image):
    max_bytes = 5 * 1024 * 1024
    if image.size > max_bytes:
        raise ValidationError("Fault photos must be no larger than 5 MB.")

    try:
        image_file = Image.open(image)
        if image_file.format not in {"JPEG", "PNG"}:
            raise ValidationError("Fault photos must be JPEG or PNG images.")
        image_file.verify()
    except (UnidentifiedImageError, OSError, ValueError):
        raise ValidationError("Upload a valid JPEG or PNG image.")
    finally:
        if hasattr(image, "seek"):
            image.seek(0)


class FaultReport(models.Model):
    class Priority(models.TextChoices):
        LOW = "Low", "Low"
        MEDIUM = "Medium", "Medium"
        HIGH = "High", "High"

    class Status(models.TextChoices):
        SUBMITTED = "Submitted", "Submitted"
        ASSIGNED = "Assigned", "Assigned"
        IN_PROGRESS = "In Progress", "In Progress"
        COMPLETED = "Completed", "Completed"

    reference_id = models.CharField(max_length=20, unique=True, editable=False, null=True, blank=True)
    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="fault_reports"
    )
    facility = models.ForeignKey(Facility, on_delete=models.PROTECT, related_name="fault_reports")
    category = models.ForeignKey(
        FaultCategory, on_delete=models.PROTECT, related_name="fault_reports"
    )
    description = models.TextField()
    date_time_noticed = models.DateTimeField(blank=True, null=True)
    safety_info = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="fault_reports/%Y/%m/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png"]), validate_fault_image],
    )
    priority = models.CharField(max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SUBMITTED)
    is_possible_duplicate = models.BooleanField(default=False)
    expected_resolution_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status", "expected_resolution_date"]),
            models.Index(fields=["reporter", "-created_at"]),
        ]

    def save(self, *args, **kwargs):
        if self.reference_id or self.pk:
            return super().save(*args, **kwargs)

        # Insert once to obtain a database-generated ID, then make the public
        # reference from that ID. The transaction avoids exposing a blank ID.
        with transaction.atomic():
            super().save(*args, **kwargs)
            self.reference_id = f"CF-{timezone.localdate().year}-{self.pk:04d}"
            type(self).objects.filter(pk=self.pk).update(reference_id=self.reference_id)

    def __str__(self):
        return self.reference_id or f"Fault report #{self.pk or 'new'}"


class MaintenanceAssignment(models.Model):
    class AssignmentStatus(models.TextChoices):
        ASSIGNED = "Assigned", "Assigned"
        IN_PROGRESS = "In Progress", "In Progress"
        COMPLETED = "Completed", "Completed"
        CANCELLED = "Cancelled", "Cancelled"

    fault_report = models.ForeignKey(
        FaultReport, on_delete=models.CASCADE, related_name="assignments"
    )
    assigned_staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="maintenance_assignments",
    )
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_assignments",
    )
    assigned_date = models.DateTimeField(default=timezone.now)
    assignment_status = models.CharField(
        max_length=20, choices=AssignmentStatus.choices, default=AssignmentStatus.ASSIGNED
    )

    class Meta:
        ordering = ["-assigned_date"]

    def clean(self):
        super().clean()
        errors = {}
        if self.assigned_staff_id and self.assigned_staff.role != User.Role.MAINTENANCE_STAFF:
            errors["assigned_staff"] = "The assigned user must have the Maintenance Staff role."
        if self.assigned_by_id and self.assigned_by.role != User.Role.MAINTENANCE_MANAGER:
            errors["assigned_by"] = "Only a Maintenance Manager can create an assignment."
        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"{self.fault_report} → {self.assigned_staff.full_name}"


class StatusHistory(models.Model):
    fault_report = models.ForeignKey(
        FaultReport, on_delete=models.CASCADE, related_name="status_history"
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="status_updates"
    )
    previous_status = models.CharField(max_length=20, choices=FaultReport.Status.choices)
    new_status = models.CharField(max_length=20, choices=FaultReport.Status.choices)
    remarks = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["updated_at"]

    def clean(self):
        super().clean()
        if self.new_status == FaultReport.Status.COMPLETED and not self.remarks.strip():
            raise ValidationError({"remarks": "Add a repair description when completing a report."})

    def __str__(self):
        return f"{self.fault_report}: {self.previous_status} → {self.new_status}"


class Notification(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications"
    )
    fault_report = models.ForeignKey(
        FaultReport, on_delete=models.CASCADE, related_name="notifications"
    )
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Notification for {self.user.email}: {self.fault_report}"
