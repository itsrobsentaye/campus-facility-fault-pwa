Requirement Analysis Document(RAD)

1.Introduction

1.1.Purpose of the Document

The purpose of this Requirements Analysis Document (RAD) is to define and document the requirements of the Campus Facility Fault Reporting and Maintenance Management System.
The document aims to establish a clear understanding of the problems associated with the existing campus facility fault reporting and maintenance process, particularly the reliance on informal communication, difficulty accessing responsible personnel, lack of complaint documentation, limited maintenance progress visibility, and insufficient follow-up on unresolved faults.
It provides a foundation for identifying the functional and non-functional requirements, defining the system's scope, and guiding the design, development, and testing of the proposed system.

Target Audience

This document is intended for the following stakeholders:
Target audience	Purpose of the document
Project Supervisor / Instructor	Review the project requirements, scope, and objectives.
Project Development Team	Understand the system requirements and use them as a guide during design and implementation.
Students and Lecturers	Understand how the proposed system will support facility fault reporting and request tracking.
Proctors / Facility Coordinators	Understand their potential role in receiving, coordinating, and monitoring maintenance requests.
Maintenance Personnel	Understand how maintenance tasks will be assigned, updated, and documented.
University Administrators	Understand the proposed system's purpose and its potential contribution to campus facility management.


1.2. Scope of the System

1.2.1. System Name
Campus Facility Fault Reporting and Maintenance Management System (CFFRMMS).


1.2.2. What the System Will Do (In Scope)

The proposed system will provide a centralized web-based platform and mobile PWA through which campus users can report facility faults and monitor the progress of their maintenance requests.

The system will include the following capabilities:

1. User Registration and Authentication: Allow authorized campus users and system personnel to access the system according to their assigned roles.
2. Facility Fault Reporting: Allow students, lecturers, and other authorized campus users to submit fault reports by providing relevant information such as fault description, facility location, fault category, and supporting images where applicable.
3. Complaint Management: Maintain a centralized record of submitted fault reports, including their submission details, status, and assigned personnel.
4. Maintenance Request Assignment: Enable authorized personnel to review reported faults and assign maintenance tasks to responsible maintenance personnel.
5. Maintenance Progress Tracking: Allow users to monitor the status of their submitted complaints, from initial submission through assignment and maintenance to completion.
6. Notifications and Updates: Inform relevant users about important changes, such as complaint acknowledgment, task assignment, progress updates, and completion.
7. Unresolved Request Monitoring: Maintain visibility of pending and overdue maintenance requests to support follow-up and prevent complaints from being overlooked.
8. Maintenance Records and Reporting: Maintain records of reported faults, assigned tasks, maintenance activities, and completed requests to support administrative monitoring.

1.2.3. What the System Will NOT Do (Out of Scope)

To maintain a realistic development scope, the following functionalities will not be included in the initial version:
1. Perform Physical Maintenance: The system will not physically repair damaged facilities or replace maintenance workers.
2. Automated Fault Detection: The system will not use sensors, IoT devices, or artificial intelligence to automatically detect infrastructure problems.
3. Maintenance Resource Procurement: The system will not handle purchasing spare parts, managing suppliers, or processing maintenance budgets.
4. Staff Payroll and Human Resource Management: The system will not manage maintenance employees' salaries, attendance, recruitment, or other HR activities.
5. Emergency Response Services: The system will not replace campus security, emergency response teams, or other urgent safety services.
6. University-Wide Financial Management: The system will not manage general university finances or maintenance expenditure.
7. Direct Control of Maintenance Personnel: The system will facilitate task assignment and progress monitoring but will not physically supervise or guarantee the actions of maintenance workers.

1.3. Objectives and Success Criteria

The overall objective of the project is to develop a centralized facility fault reporting and maintenance management system that improves the accessibility, organization, transparency, and accountability of campus maintenance requests.
The following specific objectives will guide the project.

No.	Specific objective	Measurable success criterion
1	Simplify facility fault reporting for campus users.	An authorized user can submit a complete fault report through the system in no more than 3 minutes during usability testing.
2	Establish centralized documentation of maintenance requests.	100% of successfully submitted reports are stored with a unique complaint ID and submission details.
3	Improve maintenance request assignment and accountability.	Every accepted maintenance request can be assigned to a designated responsible person, with the assignment recorded in the system.
4	Improve transparency and maintenance progress visibility.	Users can view the latest recorded status of 100% of their submitted requests.
5	Strengthen follow-up on unresolved maintenance requests.	The system identifies and displays all requests that exceed their configured expected resolution dates during testing.

Overall Project Success

The project will be considered successful when the developed system demonstrates that:
✔Campus users can independently submit and track facility fault reports.
✔Every successfully submitted report has a retrievable record.
✔Authorized personnel can review, assign, and update maintenance requests.
✔Unresolved requests remain visible for follow-up.
✔The system maintains a traceable history of maintenance request activities.
1.4 Definitions, acronyms, and abbreviations
This section explains the important terms, roles, and abbreviations used in the Campus Facility Fault Reporting and Maintenance Management System.

Definitions
●Campus Facility: Buildings, classrooms, laboratories, toilets, electricity, water systems, and other facilities found on campus.
●Fault: Any damage or problem that affects the proper functioning of a campus facility.
●Fault Reporting: The process of informing responsible personnel about a problem or damage in a campus facility.
●Maintenance: Activities performed to repair or restore damaged facilities.
●Student: A registered university student who uses the system to report and track facility faults.
●Teacher: A university teacher who uses the system to report and track facility faults.
●Administrator: A person responsible for managing user accounts, assigning user roles, managing fault categories and campus locations, and maintaining system configuration.
●Maintenance Manager: A person responsible for reviewing facility fault reports, determining priorities, assigning maintenance tasks, monitoring maintenance activities, and generating maintenance reports.
●Maintenance Staff: Personnel responsible for inspecting and repairing reported faults, performing assigned maintenance tasks, updating work progress, and recording completed maintenance work.
●User: A person who accesses the system according to their assigned role and permissions.

Acronyms and Abbreviations
●RAD: Requirements Analysis Document.
●SRS: Software Requirements Specification.
●UI: User Interface.
●DBMS: Database Management System.
●FR: Functional Requirement.
●NFR: Non-Functional Requirement.
1.5 References
The following references provide guidance for analyzing and documenting the project requirements:
●Software Engineering course lecture notes.
●Requirements Engineering principles and practices.
●IEEE 29148 – Systems and Software Engineering: Life Cycle Processes – Requirements Engineering.
●UML modeling concepts and documentation.
1.6 Overview
This document is organized into sections that describe the proposed system and establish the requirements that will guide its development.
Section 1 – Introduction: Presents the purpose of the document and identifies its intended audience.
Section 1.2 – Scope: Defines the system's name, major functionalities, boundaries, and excluded features.
Section 1.3 – Objectives and Success Criteria: Describes the project's objectives and the measurable criteria for evaluating its success.
Section 1.4 – Overview: Provides an outline of the document's organization.
Section 2 – Current System: Describes the existing facility fault reporting and maintenance process, including its major problems and limitations.
Section 3 – Proposed System: Introduces the intended solution and explains how it will improve the existing process.
Section 3.1 – Functional Requirements: Specifies the operations and services the system must provide.
Section 3.2 – Non-Functional Requirements: Defines the quality attributes and constraints the system must satisfy.

2. Current System

2.1. Description of the Current System

Currently, facility fault reporting and maintenance handling within the university relies primarily on informal communication between campus users, proctors, and maintenance personnel. There is no known centralized digital platform through which students, lecturers, and other campus users can formally register and monitor facility maintenance complaints.
For example, when students encounter problems in dormitories, such as broken door locks, lockers, or window glasses, they are expected to contact their respective proctors. The proctors may physically inspect the reported problem and communicate with the maintenance team to arrange repairs. However, complaints are generally communicated verbally without formal registration or documented follow-up.
Similar facility problems have been observed in academic buildings, classrooms, laboratories, sanitation facilities, and other campus areas.



2.2. Problems and Limitations of the Current System

The existing approach presents the following limitations:

1. Difficulty Accessing Reporting Channels: Campus users struggle to locate and contact responsible personnel, particularly proctors, making it difficult to report facility faults promptly.
2. Lack of Formal Complaint Documentation: Reported problems are communicated verbally without a centralized record, making it difficult to maintain a reliable history of reported and unresolved faults.
3. Lack of Progress Tracking: Users have no reliable means of checking whether their complaints have been received, assigned, or addressed.
4. Insufficient Follow-up and Accountability: There is no known structured mechanism for tracking assigned maintenance responsibilities or ensuring that unresolved complaints receive continued attention.
5. Prolonged Unresolved Maintenance Issues: Facility problems, including broken lockers and window glasses, may remain unresolved for extended periods, requiring users to continue experiencing the inconvenience or repeatedly seek assistance.

Overall, the current approach lacks a structured and transparent mechanism for managing maintenance requests from initial reporting through assignment, progress monitoring, and resolution. This creates difficulties in communication, follow-up, and accountability, contributing to prolonged unresolved facility problems across the campus.

3. Proposed System

3.1. Overview

The proposed Campus Facility Fault Reporting and Maintenance Management System (CFFRMMS) is a centralized system accessible through a website and mobile PWA, designed to improve the reporting, coordination, tracking, and management of campus facility maintenance requests.

The system will provide a common platform where students, lecturers, and other authorized campus users can report facility faults without having to physically locate proctors or maintenance personnel. Each submitted report will be registered and assigned a unique identification number, allowing users to receive confirmation and monitor its progress.

Authorized administrative personnel will be able to review submitted reports, assign maintenance tasks to responsible personnel, and monitor their progress. Maintenance personnel will be able to view assigned tasks and update their status as work progresses. Users will receive updates regarding important changes to their submitted requests.

The system will maintain centralized maintenance records, making pending, ongoing, and completed requests visible to authorized personnel. It will also support the identification and follow-up of overdue requests to reduce the likelihood of complaints being overlooked.

The proposed system will follow a centralized architecture consisting of user-facing web and mobile interfaces, a backend application responsible for processing requests and managing system operations, and a centralized database for storing user information, fault reports, assignments, and maintenance records.

Through these capabilities, the system aims to address the existing limitations associated with informal reporting, inaccessible reporting channels, lack of complaint documentation, limited progress visibility, and insufficient maintenance follow-up and accountability.

3.2. Functional Requirements

The following functional requirements describe the operations the proposed system shall provide.

ID	Requirement Description	Priority	Actor
FR-01	The system shall allow authorized users to register and log in using their credentials.	High	User
FR-02	The system shall provide role-based access to system functionalities according to the user's assigned role.	High	System
FR-03	The system shall allow campus users to submit facility fault reports by providing the fault description, category, location, and supporting images where applicable.	High	User
FR-04	The system shall automatically generate a unique identification number for each successfully submitted fault report.	High	System
FR-05	The system shall allow users to view the details and current status of their submitted fault reports.	High	User
FR-06	The system shall allow authorized administrative personnel to view and review submitted fault reports.	High	Admin
FR-07	The system shall allow authorized administrative personnel to assign maintenance requests to responsible maintenance personnel.	High	Admin
FR-08	The system shall allow maintenance personnel to view the maintenance tasks assigned to them.	High	Maintenance Personnel
FR-09	The system shall allow maintenance personnel to update the status of their assigned maintenance tasks.	High	Maintenance Personnel
FR-10	The system shall notify relevant users when their submitted requests are acknowledged, assigned, updated, or marked as completed.	Medium	System
FR-11	The system shall allow authorized administrative personnel to identify and monitor pending and overdue maintenance requests.	High	Admin
FR-12	The system shall maintain a record of maintenance request activities, including submission, assignment, status changes, and completion.	High	System
FR-13	The system shall allow authorized administrative personnel to view maintenance request summaries and reports.	Medium	Admin
 
"Admin" represents authorized personnel responsible for coordinating maintenance requests. The exact administrative role and whether proctors will have this responsibility would be confirmed during system design.

3.3. Non-Functional Requirements

Non-functional requirements define the quality attributes, operational conditions, and constraints that the proposed system must satisfy.

3.3.1 User Interface and Human Factors

ID	Requirement
NFR-01	The system shall provide a simple, intuitive, and consistent user interface across the website and mobile application.
NFR-02	The system shall provide clear navigation and understandable instructions so that users with basic digital literacy can operate it.
NFR-03	The system shall provide responsive layouts suitable for desktop computers, tablets, and mobile devices.

3.3.2 Documentation

ID	Requirement
NFR-04	The project shall include a user guide explaining how to access the system, submit fault reports, and monitor maintenance requests.
NFR-05	The project shall include an administrative guide explaining user management, complaint assignment, and maintenance request monitoring.

3.3.3 Hardware Considerations

ID	Requirement
NFR-06	The system shall operate on commonly available computers and smartphones without requiring specialized hardware.
NFR-07	The mobile application shall be compatible with supported Android devices, while the website shall operate through modern web browsers.

3.3.4 Performance Characteristics

ID	Requirement
NFR-08	The system shall process ordinary user requests and display results within 3 seconds under normal operating conditions.
NFR-09	The system shall save successfully submitted fault reports without unnecessary delays under normal network conditions.

3.3.5 Error Handling and Extreme Conditions

ID	Requirement
NFR-10	The system shall validate user inputs and display clear error messages when submitted information is invalid or incomplete.
NFR-11	The system shall inform users when a network or server problem prevents a request from being completed.
NFR-12	The system shall prevent incomplete or unsuccessful submissions from being presented as successfully registered maintenance requests.

3.3.6 Quality Issues

ID	Requirement
NFR-13	The system shall maintain data consistency between the web application, mobile application, and centralized database.
NFR-14	The system shall be maintainable through a modular structure that allows individual components to be modified without unnecessarily affecting other components.
NFR-15	The system shall maintain accurate and traceable records of maintenance request activities.

3.3.7 System Modifications

ID	Requirement
NFR-16	The system shall be designed to allow future addition of facility categories, user roles, and maintenance management functionalities without requiring complete system redevelopment.

3.3.8 Physical Environment

ID	Requirement
NFR-17	The system shall not require specialized physical environmental conditions or dedicated hardware for end users, as it will operate through standard computing devices.

3.3.9 Security Issues

ID	Requirement
NFR-18	The system shall require user authentication before granting access to protected system functionalities.
NFR-19	The system shall enforce role-based access control to ensure users can only access functionalities and information permitted by their assigned roles.
NFR-20	The system shall securely store user passwords using appropriate password-hashing mechanisms.
NFR-21	The system shall prevent unauthorized users from modifying, assigning, or updating maintenance requests.

3.3.10 Resource Issues

ID	Requirement
NFR-22	The system shall be developed using available development resources and technologies that are suitable for the project's academic scope and budget constraints.
NFR-23	The system shall minimize infrastructure and operational requirements to support practical deployment and maintenance within the university environment.


3.4 Pseudorequirements

The CFFRMMS shall follow the following design constraints, technology standards, and implementation decisions:

1. Backend Technology: The backend must be developed using Python and the Django framework.
2. Frontend Technology: The user interface must be developed using HTML5, CSS3, JavaScript, Bootstrap 5, and Django Templates.
3. Database Technology: The system must use PostgreSQL as its centralized relational database management system.
4. System Architecture: The system must follow a three-layer architecture consisting of the presentation layer, application/business logic layer, and data layer.
5. Mobile Application: The mobile-accessible version must be implemented as a Progressive Web App (PWA), sharing the same application backend and database as the website.
6. Offline Functionality: The PWA must support basic offline access using a Service Worker and caching of essential application resources. Operations requiring server communication must require an active internet connection.
7. Responsive Design: The user interface must adapt to desktop computers, tablets, and mobile devices.
8. Version Control: Git must be used for source-code version control, with GitHub serving as the project's remote repository.
9. Browser Compatibility: The system must support modern web browsers with PWA capabilities.
10. Development Environment: The system must be developed using Visual Studio Code or a compatible code editor.

3.5. System Models

3.5.1 Scenarios

Scenario 1: Assigning a Reported Classroom Fault (Web Application)

An administrative user named Daniel, acting as a System Administrator, receives a newly submitted report about a faulty electrical socket in a classroom.

1.Daniel opens the CFFRMMS website using his computer.
2.He logs into his administrator account.
3.He navigates to the Manage Reports page.
4.He views the newly submitted classroom electrical fault report.
5.He opens the report to review its description, category, and location.
6.He selects an available maintenance staff member and assigns the report.
7.The system records the assignment and updates the report status.
8.The system notifies the assigned maintenance staff member and the student who submitted the report.

Scenario 2: Reporting a Dormitory Door Lock Fault (Mobile PWA)

A student named Sara, acting as a Student, discovers that the door lock of her dormitory room is not working.

1.Sara opens the installed CFFRMMS PWA on her smartphone.
2.She logs into her student account.
3.She navigates to the Report a Fault page.
4.She selects Door/Lock Fault as the category.
5.She enters her dormitory and room location and describes the problem.
6.She submits the report while connected to the internet.
7.The system records the report, generates a unique report ID, and displays a submission confirmation.
8.Sara later opens the PWA and navigates to My Reports to check the latest recorded status of her complaint.

3.5.2 Use Case Model

A. Use Case Diagram

The diagram below illustrates the main interactions between the system and its actors.

                                   Figure   Use Case Diagram

B.Actors
Actor	Responsibilities
Student	Signs in, submits facility fault reports, and views/tracks reports the student is authorized to access.
Teacher	Signs in, submits facility fault reports, and views/tracks reports the teacher is authorized to access.
Maintenance Staff	Views assigned tasks, updates work status, adds progress notes, and records repair details when resolving a report.
Maintenance Manager	Reviews reports, checks possible duplicates, sets category and priority, assigns staff or teams, filters reports, and views summaries.
Administrator	Manages user accounts and roles, report categories, facility/location records, and system configuration.

C.Detailed use case 

UC-01 — Submit Fault Report

Field	Description
Use case ID	UC-01
Primary actor	Student or Lecturer
Goal	Submit a facility fault report and receive confirmation.
Preconditions	The user has an active account and is logged in; the device can reach the server.
Trigger	The user discovers a facility fault and chooses to report it.
Main flow	1.User opens Report a Fault.
2.System displays the form. 
3.User selects category. 
4.User enters location and description. 
5.User may attach an image
6.User submits.
7.Django validates the request.  
8.Django saves the report in PostgreSQL.  
9.System provides a unique report ID and confirmation.
Alternate flow A	Required information is missing or invalid: the system displays validation messages and does not save the report.
Alternate flow B	The device is offline: submission cannot be completed; the system explains that internet access is required. No successful submission or report ID is shown.
Alternate flow C	A server/database save error occurs: the system displays an error and does not claim the report was submitted.
Postconditions	On success, a report record with a unique ID exists and is available to authorized administrative users; the reporter can view it in My Reports.

UC-02 — Assign Maintenance Request

Field	Description
Use case ID	UC-02
Primary actor	System Administrator (proposed software role)
Goal	Assign a submitted fault report to a maintenance staff member.
Preconditions	The administrator is authenticated and authorized; a submitted report exists; an eligible maintenance staff account is available.
Trigger	The administrator opens a new or unassigned report.
Main flow	1.Administrator opens Manage Reports.  
2.System displays reports. 
3.Administrator selects a report.  
4.System displays report details. 
5.Administrator reviews the report.  
6.Administrator selects a maintenance staff member. Administrator confirms assignment.  
7.Django records the assignment and updates the report status.  
8.Backend triggers notifications/alerts for the assigned staff member and reporter.
Alternate flow A	No suitable staff member is available: the report remains unassigned and visible for later action.
Alternate flow B	The selected staff account is unavailable or ineligible: the administrator selects another eligible staff member.
Alternate flow C	Assignment persistence fails: the system reports the failure and retains the previous saved assignment/status state.
Postconditions	The assignment is stored; the assigned staff member can see the task; the report status reflects the recorded assignment.

3.5.3 Object Model

A. UML Class Diagram

                                                             Figure UML class diagram


B. Description of the Classes

Class	Description
User	Represents system users, including students, lecturers, administrators, and maintenance staff.
Facility	Stores information about campus facilities where faults may occur, such as classrooms and dormitories.
FaultReport	Stores submitted fault details, including category, description, location, submission date, and current status.
MaintenanceAssignment	Records the assignment of a fault report to a maintenance staff member.
StatusHistory	Maintains a record of status changes made to a fault report, including who made the update and when.

C. Relationships Between Classes

●User – FaultReport: One user can submit multiple fault reports, but each report has one submitting user.
●Facility – FaultReport: One facility can have multiple fault reports, but each report refers to one facility or location.
●FaultReport – MaintenanceAssignment: One report can have multiple assignment records over time, while each assignment belongs to one report.
●User – MaintenanceAssignment: One maintenance staff member can receive multiple assignments, while each assignment is assigned to one staff member.
●User – StatusHistory: One user can make multiple status updates, while each history record identifies the user who made it.
●FaultReport – StatusHistory: One fault report can have multiple status history records, while each history record belongs to one report.

3.5.4 Dynamic Model

The dynamic model explains how the system changes over time. It includes the fault report state machine and a sequence diagram for report submission and assignment.

                                           Figure  State machine diagram



Figure Sequence diagram

3.5.5 User interface: navigational paths and screen mock-ups

Every user starts at sign-in and then lands on the dashboard for their role. The screens below are low-fidelity mock-ups that show the information and controls required, not final visual designs. Server-side authorization protects every page and record.

Figure  Navigational paths by role

Student / Teacher dashboard


The reporter dashboard provides access to submitting a new fault report, viewing the user's reports, and checking their current statuses. It displays recent reports and a clear action for creating a report.

 Submit fault report screen


The form contains required category, campus location, and description fields. Date/time noticed, safety information, and an image are optional. The interface should show validation feedback and display the unique report reference after successful submission. Image restrictions follow the requirements: JPEG/PNG and a maximum size of 5 MB.

Maintenance Manager dashboard


The manager dashboard provides a report queue, filters, and controls for reviewing category, priority, possible duplicates, and assignment. It also provides access to summary counts by status, priority, and category. Maintenance Staff task details


The task details screen displays the report reference, location, priority, and current status. Maintenance Staff can add progress notes and update status. A repair description is required when resolving a report.

 Administrator management screen

The administrator screen groups user account management, role management, fault category management, and campus location management. These functions are restricted to the Administrator role.