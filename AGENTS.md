# Project Rules & RAD Compliance (CFFRMMS)
You are building the "Campus Facility Fault Reporting and Maintenance Management System (CFFRMMS)" as a Progressive Web App (PWA) strictly following @docs/RAD.md.
1. Tech Stack: Python, Django, HTML5, CSS3, Vanilla JS, Bootstrap 5, Django Templates, and PostgreSQL. Do not use React, Next.js, or Tailwind.
2. Architecture: Strict three-layer architecture (Presentation: Templates/Static, Business Logic: Views/Services/Forms, Data: Models/PostgreSQL).
3. Roles: Enforce Role-Based Access Control (RBAC) for 5 roles: Student, Teacher, Maintenance Staff, Maintenance Manager, and Administrator.
4. Status Flow: Strictly follow `Submitted` -> `Assigned` -> `In Progress` -> `Completed`.
5. Beginner Workflow: Always explain what you built in plain English at the end, run terminal commands for me (or give the exact command), and verify `python manage.py check` passes with zero errors.
