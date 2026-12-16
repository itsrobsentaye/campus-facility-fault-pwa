from django.core.management.base import BaseCommand
from django.db import transaction

from maintenance.models import Facility, FaultCategory, User


class Command(BaseCommand):
    help = "Create sample facilities, fault categories, and one account for each role."

    PASSWORD = "Campus2026!"

    @transaction.atomic
    def handle(self, *args, **options):
        facilities = [
            ("Main Classroom Block", Facility.FacilityType.CLASSROOM, "Block A / Room 2"),
            ("Student Residence", Facility.FacilityType.DORMITORY, "Dormitory 1 / Room 12"),
            ("Science Laboratory", Facility.FacilityType.LABORATORY, "Block B / Lab 1"),
            ("Central Restroom", Facility.FacilityType.SANITATION, "Block A / Ground Floor"),
            ("Administration Office", Facility.FacilityType.OFFICE, "Admin Block / Office 3"),
        ]
        for name, facility_type, location in facilities:
            Facility.objects.get_or_create(
                facility_name=name, location=location,
                defaults={"facility_type": facility_type},
            )

        categories = [
            ("Electrical", "Electrical faults, lighting, and power outlets."),
            ("Plumbing", "Water supply, drainage, and plumbing faults."),
            ("Furniture", "Desks, chairs, lockers, and other furniture."),
            ("Door/Lock", "Doors, windows, locks, and access hardware."),
            ("IT/Network", "Campus computers, network, and connectivity."),
        ]
        for name, description in categories:
            FaultCategory.objects.get_or_create(name=name, defaults={"description": description})

        accounts = [
            ("student@example.com", "Sara Student", User.Role.STUDENT, False),
            ("teacher@example.com", "Tomas Teacher", User.Role.TEACHER, False),
            ("staff@example.com", "Mina Maintenance", User.Role.MAINTENANCE_STAFF, False),
            ("manager@example.com", "Morgan Manager", User.Role.MAINTENANCE_MANAGER, False),
            ("admin@example.com", "Alex Administrator", User.Role.ADMINISTRATOR, True),
        ]
        for email, full_name, role, is_admin in accounts:
            user, created = User.objects.get_or_create(
                email=email,
                defaults={
                    "full_name": full_name,
                    "role": role,
                    "is_staff": is_admin,
                    "is_superuser": is_admin,
                    "is_active": True,
                },
            )
            if created:
                user.set_password(self.PASSWORD)
                user.save(update_fields=["password"])
                action = "Created"
            else:
                action = "Kept existing"
            self.stdout.write(f"{action} {role} account: {email}")

        self.stdout.write(self.style.SUCCESS("Sample facilities and categories are ready."))
        self.stdout.write(self.style.SUCCESS(f"New test accounts use password: {self.PASSWORD}"))
