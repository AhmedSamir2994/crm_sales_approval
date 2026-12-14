from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    # APR-01: training_max_discount, training_approval_required
    # APR-02: training_request_reason, training_decision_state, request actions
    # APR-03: approve / reject actions, decision fields
    # APR-04: training_request_snapshot, training_approval_status
    # APR-05: action_confirm() guard, copy(), cancel/draft reset
