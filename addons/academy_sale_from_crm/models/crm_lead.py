from odoo import models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    # SAL-01: override action_sale_quotations_new with eligibility checks
