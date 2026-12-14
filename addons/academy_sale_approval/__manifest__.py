{
    "name": "Academy Sale Approval",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "summary": "Discount approval for CRM-linked quotations",
    "depends": ["academy_sale_from_crm"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/sale_order_views.xml",
    ],
    "license": "LGPL-3",
    "application": False,
    "installable": True,
}
