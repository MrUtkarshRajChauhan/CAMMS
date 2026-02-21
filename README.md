Here is a clean, text-based README that focuses on the core logic. It’s concise enough for a lab submission but professional enough for a portfolio.

Asset & Maintenance Tracking System
A Django-based application to manage campus hardware inventory and maintenance workflows.

1. Data Models
App: Assets

Building & Room: Tracks physical locations. A custom clean() method prevents assigning rooms to floors that don't exist in a building.

Asset: Tracks equipment type and status.

AssetDetail: A 1:1 extension for warranty and vendor info, keeping the main table lightweight.

App: Maintenance

MaintenanceRequest: Handles the lifecycle of an issue (Pending → In Progress → Resolved) linked directly to a specific asset.

2. Key Database Queries
The dashboard uses the Django ORM to pull live data:

Faulty Equipment: Filters for all assets where operational_status is False.

Maintenance Load: Annotates each asset with the total count of its related maintenance requests.

Urgent Queue: Pulls "High" priority tasks while excluding those already "Resolved."

Global Summary: Groups requests by status to show total counts for the dashboard header.

3. Business Logic & Rules
Read: Users can filter the entire database by status, priority, or asset type using URL parameters.

Update Integrity: Once a request is marked Resolved, it is locked for editing to preserve historical audit data.

Safe Deletion: To protect active work, requests can only be deleted if they are still in the Pending stage.