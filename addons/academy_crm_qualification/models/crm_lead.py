from odoo import fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    training_customer_need = fields.Text(string="Customer Need")
    training_budget_band = fields.Selection(
        selection=[
            ("unknown", "Unknown"),
            ("low", "Low"),
            ("medium", "Medium"),
            ("high", "High"),
        ],
        string="Budget Band",
        default="unknown",
        required=True,
    )
    training_followup_date = fields.Date(string="Next Follow-up")
