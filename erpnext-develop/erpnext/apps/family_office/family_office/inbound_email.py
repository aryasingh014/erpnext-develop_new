
import frappe
from frappe.email.receive import get_attachments

def process_inbound(mail):
    """Called by Frappe inbound email hook. mail is the parsed email dict."""
    # Basic: if subject contains 'AUTOPAY' or from a preapproved vendor, create an approval request and auto-approve if amount < threshold
    try:
        subject = mail.get('subject','')
        frm = mail.get('from')
        body = mail.get('content','')
        # naive parse: look for AMOUNT: <number>
        amt = None
        import re
        m = re.search(r'([0-9]+(?:\.[0-9]{1,2})?)', subject or '') or re.search(r'AMOUNT[:\s]*([0-9]+(?:\.[0-9]{1,2})?)', body or '', re.I)
        if m:
            amt = float(m.group(1))
        # create request
        doc = frappe.get_doc({
            "doctype":"Approval Request",
            "title": subject[:140] or "Invoice via Email",
            "amount": amt or 0.0,
            "requester": "_Auto",
            "status": "Requested"
        }).insert(ignore_permissions=True)
        # if vendor preapproved or amount below threshold, auto-approve
        THRESHOLD = frappe.get_conf().get('family_office_auto_approve_threshold') or 500
        preapproved = any(k in (frm or "").lower() for k in ["trustedvendor@example.com","maintenance@"])
        if preapproved or (amt and float(amt) <= float(THRESHOLD)):
            doc.status = "Approved"
            doc.save()
            return "Processed and auto-approved"
        return "Processed as request"
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "family_office.inbound")
        return "Error processing inbound"
