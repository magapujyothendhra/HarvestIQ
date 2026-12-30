# HarvestIQ Decision Log

## Monthly Trader Statement – Approved Change Request

**Approved by:** Snehal Kulkarni, Partner, Panchganga Gul Adat  
**Approval date:** 30 December 2026

**Status: APPROVED – Addition to the current release.**

### Approved Decisions

1. **Statement format:** Standard Excel workbook.
2. **Monthly cut-off:** Last working day of each month.
3. **Effort estimate:** 6 person-days for the agreed scope and assumptions.
4. **Priority:** Market comparison and farmer patti-to-trader matching remain the first priority.
5. **Dashboard enhancements:** Deferred to accommodate the monthly trader statement.
6. **Scope control:** No additional dashboard automation, formats, or features without client approval.

### Incomplete Matching and Reconciliation

- Complete and validate all possible patti-to-trader matches.
- Report unmatched pattis separately in an exception report.
- Mark affected trader balances as provisional when matching is incomplete.
- Defer statements where reliable balances cannot be established.
- Do not present unverified balances as final.

### Dependencies and Assumptions

- Required source data is available and reasonably complete.
- Matching results are available for linked sales calculations.
- Payment dates and transaction details are sufficiently reliable for reconciliation and ageing.
- The 6 person-day estimate applies to the agreed Excel format and monthly cut-off, without additional features.

### Final Decision

The client confirmed that the Excel format, last-working-day cut-off, 6 person-day estimate, and priority of market comparison and patti matching stand as approved and recorded. The approval is closed and does not need to be reopened.

## Dashboard Data Visibility – Client Requirement

**Status: CLIENT REQUIREMENT – RECORDED 30 December 2026**

- The staff-facing dashboard must not display which trader owes what.
- Do not show trader-wise outstanding balances, debt amounts, or trader-specific dues on the staff dashboard.
- Staff may access the dashboard, so trader-specific financial liability information must be excluded from the staff view.
- Any trader-wise outstanding information needed for the approved monthly statement must be kept outside the staff-facing dashboard and access-restricted to authorised management/partner users.
- Dashboard summaries for staff must not reveal trader-level amounts indirectly through drill-downs, exports, filters, or detail views.

**Implementation note:** Apply role-based access controls and verify that staff users cannot retrieve trader-wise outstanding information through the dashboard interface or its underlying data endpoints. This requirement does not cancel the approved monthly Excel statement; it restricts who can see trader-specific financial details.


### Trader Statement Access Control – Implementation

- Individual trader outstanding balances and dues must not be visible to staff.
- Keep the monthly trader Excel statement separate from the staff-facing dashboard.
- Restrict access to the statement workbook and trader-level financial details to authorised partners/management only.
- Do not expose trader-level balances through staff dashboard downloads, exports, filters, drill-downs, or underlying data endpoints.
- Confirm the authorised recipients and access permissions before distributing each monthly workbook.
- Test using a staff-level account to verify that trader-specific balances cannot be viewed or downloaded.

**Clarification:** The client explicitly prohibited showing which trader owes what on the staff-facing dashboard. Restricting the Excel statement to authorised partners/management is the access-control approach recorded for implementation; confirm the final recipient list with the client.


## Confirmed Dashboard Role-Based Visibility – Snehal's Clarification

**Confirmed by:** Snehal Kulkarni, Partner, Panchganga Gul Adat  
**Confirmation date:** 30 December 2026, 6:35 pm  
**Status:** CONFIRMED – AGREED REQUIREMENT

### Access rules

- **Staff:** May see the overall dashboard only. Staff must not see trader names, trader-wise outstanding balances, or which trader owes what.
- **Partners and authorised management:** May access the partners-only view containing trader names and the amount each trader owes.
- This restriction applies consistently to dashboard filters, drill-downs, detail pages, downloads, and exports. Staff must not be able to reveal trader-level information through any of these routes.
- The partners-only view must be access-controlled and must not be exposed to staff accounts.

### Required testing

Include role-based access testing in the project test plan:

1. **Staff account:** Verify that the overall dashboard is visible, but trader names, individual dues, and trader-level balances are not visible or retrievable through filters, drill-downs, URLs, downloads, exports, or underlying data endpoints.
2. **Partner account:** Verify that the partners-only view displays trader names and their corresponding outstanding amounts as authorised.
3. **Management account:** Verify that authorised management can access the same permitted trader-level information.
4. **Access denial:** Verify that staff cannot open or obtain the partners-only view by directly navigating to its URL or calling its data endpoints.
5. **Export checks:** Verify that staff exports contain only permitted overall dashboard information and never include trader-level names or dues.

**Acceptance condition:** The release is not considered to have satisfied this requirement until the staff and partners/management role tests above have been completed and recorded. The partners-only view and its access controls must be included in testing.

## Day 11 – Dashboard Visibility and Partners-Only View Reaffirmed

**Confirmed by:** Snehal Kulkarni, Partner, Panchganga Gul Adat  
**Project day:** Day 11  
**Confirmation date:** 30 December 2026  
**Status:** AGREED – CONFIRMED BY CLIENT

Snehal reaffirmed that the agreed dashboard access position stands:

- **Staff** may see only the overall dashboard. Staff must not see trader names, trader-wise outstanding balances, or which trader owes what.
- **Partners and authorised management** may access the partners-only view showing trader names and the corresponding amounts owed.
- The partners-only restriction applies to filters, drill-downs, detail views, direct URLs, downloads, exports, and underlying data endpoints.
- The partners-only view must remain in the project testing plan.

### Day 11 testing requirement

1. Test with a staff account and verify that only the overall dashboard is visible and that trader-level information cannot be viewed or retrieved through any dashboard route or data endpoint.
2. Test with a partner account and verify access to the partners-only view and trader-level outstanding amounts.
3. Test with an authorised management account and verify the same permitted access.
4. Attempt direct access to the partners-only URL and data endpoints using a staff account; access must be denied.
5. Verify staff downloads and exports contain no trader names or trader-level dues.

**Acceptance condition:** Record the staff and partner/management role-based test results before treating this requirement as satisfied. This Day 11 entry confirms the existing agreed requirement; it does not introduce a new scope change.

