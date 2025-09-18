
import frappe
from frappe.utils import now_datetime

def check_petty_cash_threshold():
    """Check users' petty-cash balances (stored in a doctype or external) and notify HOO if below 50%"""
    # This is a placeholder: implement actual logic based on your 'Petty Cash' DocType.
    # For demo, we'll create a notification in the error log if a dummy user 'petty.user' below threshold.
    try:
        # Example: get all 'Petty Cash' documents (if exist)
        if frappe.db.exists('DocType', 'Petty Cash'):
            rows = frappe.get_all('Petty Cash', fields=['name','owner','balance','limit'])
            for r in rows:
                if r.get('limit') and r.get('balance') is not None:
                    limit = float(r.get('limit') or 0)
                    bal = float(r.get('balance') or 0)
                    if limit>0 and bal/limit <= 0.5:
                        # send alert to HOO: create Notification entry or email
                        message = f"Petty cash low for {r.get('name')} owner {r.get('owner')} balance {bal} of {limit}"
                        frappe.log_error(message, 'family_office.petty_cash_alert')
        else:
            frappe.log_error('No Petty Cash doctype found - skip check', 'family_office.petty_cash')
    except Exception:
        frappe.log_error(frappe.get_traceback(), 'family_office.check_petty_cash_threshold')

def daily_summary():
    # placeholder for daily summary task
    frappe.log_error('Daily summary run at ' + str(now_datetime()), 'family_office.daily_summary')
