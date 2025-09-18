
import frappe

def execute(filters=None):
    filters = filters or {}
    data = frappe.get_all('Approval Request', filters=filters, fields=['name','title','amount','status','requester','approver','creation'])
    columns = [
        {'label':'Name','fieldname':'name','fieldtype':'Link','options':'Approval Request'},
        {'label':'Title','fieldname':'title','fieldtype':'Data'},
        {'label':'Amount','fieldname':'amount','fieldtype':'Currency'},
        {'label':'Status','fieldname':'status','fieldtype':'Data'},
        {'label':'Requester','fieldname':'requester','fieldtype':'Link','options':'User'},
        {'label':'Approver','fieldname':'approver','fieldtype':'Link','options':'User'},
        {'label':'Created','fieldname':'creation','fieldtype':'Datetime'},
    ]
    return columns, data
