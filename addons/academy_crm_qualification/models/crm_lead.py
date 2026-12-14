from odoo import fields, models
from odoo.exceptions import UserError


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
    training_qualification_state = fields.Selection(
        selection=[
            ("draft", "Needs Qualification"),
            ("qualified", "Qualified"),
        ],
        string="Qualification State",
        default="draft",
        required=True,
        readonly=True,
        copy=False,
    )

    def _training_qualify_problems(self):
        """Return the list of reasons why this single record cannot be qualified."""
        self.ensure_one()
        problems = []
        if self.type != "opportunity":
            problems.append(self.env._("it is a Lead, not an opportunity"))
        if not self.active:
            problems.append(self.env._("it is archived"))
        if self.training_qualification_state != "draft":
            problems.append(self.env._("it is not in Needs Qualification"))
        if not self.partner_id:
            problems.append(self.env._("Contact is missing"))
        if not self.user_id:
            problems.append(self.env._("Salesperson is missing"))
        if not (self.training_customer_need or "").strip():
            problems.append(self.env._("Customer Need is empty"))
        if self.training_budget_band in (False, "unknown"):
            problems.append(self.env._("Budget Band must not be Unknown"))
        if not self.training_followup_date:
            problems.append(self.env._("Next Follow-up is missing"))
        elif self.training_followup_date < fields.Date.context_today(self):
            problems.append(self.env._("Next Follow-up is in the past"))
        return problems

    def action_training_qualify(self):
        """Needs Qualification -> Qualified. Validates every record before writing."""
        messages = []
        for lead in self:
            problems = lead._training_qualify_problems()
            if problems:
                messages.append(
                    self.env._(
                        '"%(name)s": %(problems)s',
                        name=lead.display_name,
                        problems="; ".join(problems),
                    )
                )
        if messages:
            raise UserError(self.env._("Cannot qualify:\n%s", "\n".join(messages)))
        self.write({"training_qualification_state": "qualified"})
        return True

    def action_training_reopen(self):
        """Qualified -> Needs Qualification. Entered values are kept."""
        wrong_state = self.filtered(
            lambda lead: lead.training_qualification_state != "qualified"
        )
        if wrong_state:
            raise UserError(
                self.env._(
                    "Only a Qualified opportunity can be reopened: %s",
                    ", ".join(wrong_state.mapped("display_name")),
                )
            )
        self.write({"training_qualification_state": "draft"})
        return True

