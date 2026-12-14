from odoo import models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    # CRM-01: training_customer_need, training_budget_band, training_followup_date
    # CRM-02: training_qualification_state, action_training_qualify, action_training_reopen
    # CRM-05: write()/copy() protection
    # CRM-06: tracking on training_qualification_state
