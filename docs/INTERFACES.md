# Shared Interfaces (agree on day 1)

## crm.lead (academy_crm_qualification)
- `training_customer_need` Text
- `training_budget_band` Selection: unknown (default) / low / medium / high
- `training_followup_date` Date
- `training_qualification_state` Selection: draft (default) / qualified — tracked, readonly
- `action_training_qualify()`, `action_training_reopen()`

## sale.order (academy_sale_from_crm / academy_sale_approval)
- `opportunity_id` (native, from sale_crm)
- `training_max_discount` Float (computed)
- `training_approval_required` Boolean (computed)
- `training_approval_status` Selection (computed, searchable): not_required / required / stale / pending / rejected / approved
- `training_decision_state` Selection: none / pending / approved / rejected
- `training_request_reason`, `training_requested_by_id`, `training_requested_at`
- `training_decided_by_id`, `training_decided_at`, `training_rejection_reason`
- `training_request_snapshot` Text (readonly, never copied)

## Security
- Group: `group_training_sales_approver`

## TODO
Fill in method signatures and shared helper names (e.g. snapshot comparison) here.
