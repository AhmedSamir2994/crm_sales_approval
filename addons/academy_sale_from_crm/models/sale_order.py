from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    # SAL-02: constrains on opportunity_id / partner_id / company_id,
    #         action_confirm() CRM eligibility check, then super()
