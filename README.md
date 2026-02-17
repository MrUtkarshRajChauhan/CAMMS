1. Database Models & Relationships
We have two main apps: assets and maintenance. The relationships are designed to maintain data integrity and prevent logical errors.

App 1: Assets
Building: Stores building names and block codes. Building name and Block code are unique to prevent duplicates.
Room: Linked to Building via a One-to-Many relationship (ForeignKey). A custom clean() method ensures a room's floor number does not exceed the building's total floors.
Asset: Linked to Room via a One-to-Many relationship (ForeignKey). It tracks the name, type (Computer, AC, etc.), and operational status.
AssetDetail (Extension): Linked to Asset via a One-to-One relationship (OneToOneField). This extends the asset model with vendor and warranty information without cluttering the main table.

App 2: Maintenance
MaintenanceRequest: Linked to Asset via a One-to-Many relationship. It tracks the issue description, status (Pending, In Progress, Resolved), and priority (Low, Medium, High).

2. Django ORM Queries Used
The system utilizes advanced Django ORM methods to generate real-time data for the dashboard without using raw SQL.

Identifying Problematic Assets:
Asset.objects.filter(operational_status=False)
Used to list all assets currently marked as broken on the dashboard.

Maintenance History Count:
Asset.objects.annotate(num_requests=Count('maintenancerequest'))
Used to calculate the total number of issues reported for every specific asset.

High Priority Tasks:
MaintenanceRequest.objects.filter(priority='High').exclude(status='Resolved')
Used to find urgent issues that still need attention by excluding completed ones.

Status Summary (Group By):
MaintenanceRequest.objects.values('status').annotate(total=Count('id'))
Used to create the status counts (e.g., Pending: 5, Resolved: 2) seen at the top of the dashboard.

3. Business Logic & CRUD Operations
Specific rules were implemented to ensure the system follows campus policy:

Read: Users can view all requests and filter them by Status, Priority, or Asset Type using GET queries in the URL.

Update: Requests marked as 'Resolved' are locked and cannot be edited further to prevent tampering with history.

Delete: A request can only be deleted if it is in 'Pending' status. This ensures that work already "In Progress" cannot be accidentally erased.