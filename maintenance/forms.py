from django import forms
from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import Facility, FaultCategory, FaultReport, StatusHistory, User


def style_fields(form):
    for field in form.fields.values():
        widget = field.widget
        css_class = "form-check-input" if isinstance(widget, forms.CheckboxInput) else (
            "form-select" if isinstance(widget, (forms.Select, forms.SelectMultiple)) else "form-control"
        )
        widget.attrs["class"] = f"{widget.attrs.get('class', '')} {css_class}".strip()


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "full_name", "role")


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = "__all__"


class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm password", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ("full_name", "email", "role")
        widgets = {"role": forms.Select()}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_fields(self)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["role"].choices = [
            (User.Role.STUDENT, "Student"),
            (User.Role.TEACHER, "Teacher"),
        ]
        style_fields(self)

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("password1") != cleaned.get("password2"):
            self.add_error("password2", "The passwords do not match.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class EmailAuthenticationForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={"autocomplete": "email", "autofocus": True}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_fields(self)


class FaultReportForm(forms.ModelForm):
    class Meta:
        model = FaultReport
        fields = ("category", "facility", "description", "date_time_noticed", "safety_info", "image")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "date_time_noticed": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "safety_info": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].queryset = FaultCategory.objects.filter(is_active=True)
        style_fields(self)


class ManagerReviewForm(forms.ModelForm):
    assigned_staff = forms.ModelChoiceField(
        queryset=User.objects.filter(role=User.Role.MAINTENANCE_STAFF, is_active=True),
        label="Assign to maintenance staff",
    )

    class Meta:
        model = FaultReport
        fields = ("category", "priority", "is_possible_duplicate", "expected_resolution_date")
        widgets = {"expected_resolution_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].queryset = FaultCategory.objects.filter(is_active=True)
        style_fields(self)


class StaffProgressForm(forms.Form):
    status = forms.ChoiceField(choices=())
    remarks = forms.CharField(
        label="Progress notes / repair description",
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
    )

    def __init__(self, *args, report, **kwargs):
        super().__init__(*args, **kwargs)
        if report.status == FaultReport.Status.ASSIGNED:
            choices = [(FaultReport.Status.IN_PROGRESS, "In Progress")]
        elif report.status == FaultReport.Status.IN_PROGRESS:
            choices = [
                (FaultReport.Status.IN_PROGRESS, "In Progress (add progress note)"),
                (FaultReport.Status.COMPLETED, "Completed"),
            ]
        else:
            choices = []
        self.fields["status"].choices = choices
        self.report = report
        style_fields(self)

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("status") == FaultReport.Status.COMPLETED and not (cleaned.get("remarks") or "").strip():
            self.add_error("remarks", "A repair description is required before completing this task.")
        return cleaned


class UserManagementForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("full_name", "email", "role", "is_active", "is_staff")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_fields(self)


class CategoryForm(forms.ModelForm):
    class Meta:
        model = FaultCategory
        fields = ("name", "description", "is_active")
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_fields(self)


class FacilityForm(forms.ModelForm):
    class Meta:
        model = Facility
        fields = ("facility_name", "facility_type", "location")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_fields(self)
