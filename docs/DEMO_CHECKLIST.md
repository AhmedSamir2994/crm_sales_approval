# Demo & Acceptance Checks
Setup: one company, a Salesperson and a separate Sales Approver, one contact, one service product, discounts at 2 decimals.

- [ ] **D1** CRM-01/02/03/05 — save incomplete opp, try Qualify, fill & Qualify, try editing contact, Reopen, edit.
- [ ] **D2** CRM-04/06 — filters (Needs Qualification, Qualified, Follow-up Due); Chatter history.
- [ ] **D3** SAL-01/02, APR-01/05 — two quotes from Qualified opp; confirm 10.00%; 10.01% needs approval; reopen source and try confirm; re-qualify.
- [ ] **D4** APR-02/03/05/06 — 15% quote: pending queue, reject with reason, resubmit, approve as 2nd user, confirm.
- [ ] **D5** APR-04/05 — approve 15%, change qty → Stale, try confirm, resubmit/approve, duplicate → new approval needed.

## Gates
- **REV-01**: install CRM addon only; run D1, D2.
- **REV-02**: fresh DB, all 3 addons; run D3–D5 + standalone quotation check. Record repo, README, tests, demo evidence.
