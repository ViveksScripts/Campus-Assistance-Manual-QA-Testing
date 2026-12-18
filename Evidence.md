# Execution notes

[Back to the run summary](README.md) · 18 December 2026 · Windows

These are written observations from the deployed student demo. All ticket inputs below are synthetic.

## BUG-01 · Lost ID card

**TC-25 and TC-26** · Reproduced twice in the in-app browser.

1. In [Assistant](https://campusassistance.vercel.app/assistant), ask “How do I get a duplicate ID card?”
2. Select “I lost my ID card. How do I get a duplicate?”
3. Compare the reply with **View ID Card details → Required documents**.
4. For the second check, reopen Assistant and send the lost-card question directly.

| Surface | Observed output |
| --- | --- |
| Assistant, both attempts | “Request the ID card online and collect the printed card from the Student Services Desk.” |
| Steps in chat | Online form, photograph and signature, card issue fee, collection. The same lost-card question appeared again as a suggestion. |
| [ID Card details](https://campusassistance.vercel.app/services/id-card) | “FIR / written complaint copy for a lost card” appeared under required documents. The payment step also mentioned the duplicate fee. |

**Impact** — A student following only the answer could arrive without the complaint copy. The details link provides a workaround. This is why the suggested severity is Medium and priority is P2.

**Retest** — Try both paths again. Check that the answer calls out the lost-card document or points directly to that requirement and removes the repeated suggestion. This finding compares two screens in the demo. University policy was outside the test.

## Request and tracking

**TC-17 to TC-23** · In-app browser, same session throughout

| Step | Observation |
| --- | --- |
| Submit as Demo Student, Admission, blank enrollment | Please confirm which documents are required for admission. |
| Confirmation | Request submitted · **CSJMU-2048** · Copy ticket ID changed to Copied |
| Track this ticket | The lookup field was empty. The new request appeared first in the list. |
| Search CSJMU-9999 | No ticket found · Raise a request |
| Search csjmu-2048 | CSJMU-2048 · Admission · Pending · 18 Dec 2026. The description matched the original input. |
| Blank Admin login | Invalid ID/Password |
| Return to Track and reload | CSJMU-2048 remained Pending. |

For a repeat run, use the ID generated in your own browser session. The original ID is a record of this run.

## Validation and search

| Case | Input | Visible result |
| --- | --- | --- |
| TC-06 to TC-09 | hOsTeL → datesheets → ZZZ-QA-404 → clear | Hostel only → Examination only → “No services matched your search” → eight services |
| TC-14 | ZZZQA404 in chat | “I couldn't find that. Please create a support request.” |
| TC-15 | Submit empty form | “Please enter your full name.” “Please select a service category.” “Please describe your issue.” |
| TC-28 | Three spaces in name and issue with ID Card selected | The same name and issue messages appeared. No category error appeared. |
