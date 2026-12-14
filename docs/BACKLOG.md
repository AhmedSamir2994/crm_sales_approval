# Backlog & Ownership

## Sprint 1 — CRM (4 working days) — addon: academy_crm_qualification
| ID | Story | Owner | Depends on |
|---|---|---|---|
| CRM-01 | Capture qualification details | Dev 1 | — |
| CRM-02 | Qualify or reopen an opportunity | Dev 2 | CRM-01 |
| CRM-03 | Show the qualification workflow in CRM | Dev 3 | CRM-01, CRM-02 |
| CRM-04 | Find opportunities that need attention | Dev 4 | CRM-01, CRM-02 |
| CRM-05 | Protect data once an opportunity is qualified | Dev 1 | CRM-01, CRM-02 |
| CRM-06 | See qualification history in Chatter | Dev 5 | CRM-02, CRM-05 |
| REV-01 | Review and demo the CRM milestone | Team Reviewer | all CRM |

## Sprint 2 — Sales & Approval (6 working days)
| ID | Story | Addon | Owner | Depends on |
|---|---|---|---|---|
| SAL-01 | Start a quotation from qualified CRM | academy_sale_from_crm | Dev 1 | CRM-02, CRM-05 |
| SAL-02 | Keep the quotation connected to the right deal | academy_sale_from_crm | Dev 3 | SAL-01 |
| APR-01 | Calculate when a discount needs approval | academy_sale_approval | Dev 2 | SAL-01 |
| APR-02 | Submit a quote for approval | academy_sale_approval | Dev 4 | SAL-02, APR-01 |
| APR-03 | Approve or reject a submitted quote | academy_sale_approval | Dev 4 | APR-02, APR-04 |
| APR-04 | Bind approval to the quoted terms | academy_sale_approval | Dev 2 | SAL-02, APR-01 |
| APR-05 | Enforce approval when confirming a quote | academy_sale_approval | Dev 3 | SAL-02, APR-03, APR-04 |
| APR-06 | Review pending approvals in Sales | academy_sale_approval | Dev 5 | APR-01..04 |
| REV-02 | Review all addons and prepare final demo | — | Team Reviewer | all |

Merge order suggestion: CRM-01 → CRM-02 → CRM-05 → CRM-03/04/06 → SAL-01 → SAL-02 → APR-01 → APR-04 → APR-02 → APR-03 → APR-05 → APR-06.

> Adjust the Dev 1–5 owner names to your actual team.
