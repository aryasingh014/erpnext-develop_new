
import frappe
from frappe.model.document import Document

class ApprovalRequest(Document):
    def validate(self):
        # basic validation: if amount > 0 ensure requester
        if self.amount and not self.requester:
            frappe.throw("Requester is required for amounts")
    def on_update(self):
        # when requested, notify HOO (Head of Operations) - example role: 'Head of Operations'
        if self.status == "Requested":
            # publish a simple notification (replace with real email/assignment)
            frappe.publish_realtime(event='approval_requested', message={'doc': self.name})
