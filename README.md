# CRM to Sales Approval — Odoo 19 Training Project

A qualified CRM opportunity becomes an approved sales order.

| Addon | Depends on | Scope |
|---|---|---|
| `academy_crm_qualification` | `crm` | Qualification fields, actions, views, Chatter (Sprint 1) |
| `academy_sale_from_crm` | `sale_crm`, `academy_crm_qualification` | Quotation entry, link integrity, CRM eligibility (Sprint 2) |
| `academy_sale_approval` | `academy_sale_from_crm` | Discount policy, approval requests/decisions, confirmation guard (Sprint 2) |

## Setup
```bash
./odoo-bin -d crm_training --addons-path=addons,<odoo>/addons -i academy_crm_qualification
./odoo-bin -d crm_training --addons-path=addons,<odoo>/addons -i academy_crm_qualification --test-tags /academy_crm_qualification --stop-after-init
```
Install order: CRM addon alone first (REV-01), then all three on a fresh DB (REV-02).

## Workflow
- One branch per story: `feature/CRM-01-capture-details`
- PR title starts with the story ID: `CRM-01: Capture qualification details`
- PR contains: summary, acceptance steps, evidence (see `.github/PULL_REQUEST_TEMPLATE.md`)
- Reviewer merges in dependency order (see `docs/BACKLOG.md`)

## Docs
- `docs/BACKLOG.md` — stories, owners, dependencies
- `docs/INTERFACES.md` — agreed field/method names (fill in on day 1)
- `docs/DEMO_CHECKLIST.md` — D1–D5 demo scripts and review gates

# crm_sales_approval