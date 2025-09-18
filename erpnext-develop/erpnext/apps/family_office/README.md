
# family_office

Custom Frappe app for Family Office features:
- Approval Request doctype
- Approval Status report
- Scheduled petty-cash threshold alerts
- Inbound email parsing to auto-approve certain vendors / thresholds (basic implementation)

Install:
1. Copy the `family_office` folder into your bench `apps` directory (e.g. frappe-bench/apps/)
2. From the bench container run:
   ```
   bench --site site1.local install-app family_office
   bench restart
   ```
